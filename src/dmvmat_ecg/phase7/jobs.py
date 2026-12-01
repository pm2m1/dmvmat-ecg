"""Finite, hash-bound PartA jobs; all arrays/checkpoints remain private."""

import json
import time
from functools import lru_cache

import numpy as np
import torch

from dmvmat_ecg.phase3b.protocol import seed
from dmvmat_ecg.phase3b.roles import Normalization
from dmvmat_ecg.phase4.runtime import mask_dict
from dmvmat_ecg.phase4.safety import new_json, project_json, sha
from dmvmat_ecg.phase6.data import Source
from dmvmat_ecg.phase6.metrics import measure
from dmvmat_ecg.phase6.models import build
from dmvmat_ecg.phase6.train import array, checkpoint

from .contract import CODE, ROOT, RUN, SSL_BATCH, SSL_SEED, SSL_STEPS, VARIANTS
from .datasets import CodeWaves, role_binding, target
from .scope import Scope
from .ssl import SSLModel, augment_physical, features, nt_xent, positive_pair
from .supervised import initialize, train_source
from .targets import fit, policy_mask
from .units import STORED_TO_MV
from .units_reuse import allowed, same_recipe

DEV = ROOT / "private/phase6_validation_run_v2"


@lru_cache(maxsize=1)
def runtime_scope():
    scope = Scope()
    scope.install()
    return scope


@lru_cache(maxsize=4)
def cached_target(domain):
    return target(domain)


def code_binding():
    # Bind numerical/data/security dependencies, not later aggregate report text.
    paths = {
        ROOT / "src/dmvmat_ecg/phase7" / name
        for name in (
            "jobs.py",
            "contract.py",
            "datasets.py",
            "patients.py",
            "code_signals.py",
            "csv_projection.py",
            "ssl.py",
            "supervised.py",
            "targets.py",
            "scope.py",
            "prepare_shards.py",
            "reference_units.py",
            "units.py",
            "units_reuse.py",
        )
    }
    paths.add(ROOT / "src/dmvmat_ecg/phase7/requirements.txt")
    for folder in ("phase6", "phase4c_placebo", "phase3b", "preprocessing", "models"):
        paths.update((ROOT / "src/dmvmat_ecg" / folder).rglob("*.py"))
    return {str(p.relative_to(ROOT)): sha(p) for p in sorted(paths) if "__pycache__" not in p.parts}


def read_source(family, architecture, outputs, s, scope):
    name = (
        f"{architecture}_{outputs}_{s}_" + ("classification" if outputs == 5 else "original")
        if family == "scratch"
        else f"{architecture}_{outputs}_{s}_{family}"
    )
    path = (DEV if family == "scratch" else RUN) / "sources" / (name + ".json")
    if not path.exists():
        raise FileNotFoundError(
            "Required source does not exist; never manufacture a historical seed"
        )
    r = json.loads(path.read_text())
    cp = ROOT / r["checkpoint"]
    if cp.suffix != ".pt" or not cp.is_relative_to(ROOT / "private"):
        raise PermissionError("Unsafe source checkpoint binding")
    scope.extra_files.add(cp)
    if sha(cp) != r["checkpoint_sha256"]:
        raise PermissionError("Source checkpoint bytes changed")
    model = build(architecture, outputs, s)
    saved = torch.load(cp, map_location="cpu", weights_only=True)
    model.load_state_dict(saved["state"] if "state" in saved else saved, strict=True)
    model.input_schema = "ecg-12x1000"
    model.eval()
    return model, r, cp, name


def ssl_job(architecture, variant):
    if architecture not in ("M4", "flat") or variant not in VARIANTS:
        raise ValueError("Only the four fixed SSL jobs")
    runtime_scope()
    torch.set_num_threads(4)
    if not (CODE / "PHYSICAL_SCALE_CONFIRMED.json").exists():
        raise PermissionError("Independent physical scale calibration not yet established")
    calibration = json.loads((CODE / "PHYSICAL_SCALE_CONFIRMED.json").read_text())
    if calibration.get("passed") is not True or calibration["stored_to_mv"] != STORED_TO_MV:
        raise PermissionError("Unresolved physical scale; no SSL")
    estimate = json.loads((CODE / "SSL_SYNTHETIC_COMPUTE_ESTIMATE.json").read_text())[architecture]
    if estimate["projected_compute_seconds"] >= 24 * 3600:
        raise PermissionError(
            "24-hour compute constraint requires pre-run documented patient subsampling decision"
        )
    data = CodeWaves("ssl")
    family = f"{architecture}_{variant}"
    folder = RUN / "ssl"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    report = folder / (family + ".json")
    cp = folder / (family + ".pt")
    startfile = folder / (family + ".started.json")
    source = DEV / "sources/M4_2_15101_original.json"
    norm = project_json(source, [("normalization",)])[("normalization",)]
    recipe = dict(
        architecture=architecture,
        variant=variant,
        steps=SSL_STEPS,
        batch=SSL_BATCH,
        seed=SSL_SEED,
        temperature=0.1,
        device="cpu",
        threads=4,
        normalization=norm,
        data_identity=data.identity,
        calibration_sha256=sha(CODE / "PHYSICAL_SCALE_CONFIRMED.json"),
        code=code_binding(),
        ssl_seed_variance_estimated=False,
    )
    if report.exists():
        old = json.loads(report.read_text())
        if old["recipe"] != recipe or sha(cp) != old["checkpoint_sha256"]:
            raise PermissionError("Completed SSL identity changed")
        return family
    if startfile.exists() or cp.exists():
        raise FileExistsError("Partial SSL job preserved; no silent restart")
    new_json(startfile, dict(recipe=recipe, started=time.time()))
    by_patient = {}
    for i, g in enumerate(data.patients):
        by_patient.setdefault(g, []).append(i)
    patients = sorted(by_patient)
    if len(patients) < SSL_BATCH:
        raise ValueError("Insufficient distinct eligible SSL patients")
    model = SSLModel(architecture)
    opt = torch.optim.AdamW(
        [p for p in model.parameters() if p.requires_grad],
        lr=0.0003,
        weight_decay=0.01,
        betas=(0.9, 0.99),
        eps=1e-8,
    )
    history = []
    started = time.monotonic()
    different = 0
    for step in range(SSL_STEPS):
        rng = np.random.default_rng(seed([SSL_SEED, step, "patients"]))
        chosen = rng.choice(len(patients), SSL_BATCH, replace=False)
        pairs = [
            positive_pair(
                by_patient[patients[int(i)]],
                variant,
                np.random.default_rng(seed([SSL_SEED, step, int(i), "exams"])),
            )
            for i in chosen
        ]
        different += sum(a != b for a, b in pairs)
        a = data[[a for a, b in pairs]]
        b = data[[b for a, b in pairs]]
        a = features(
            augment_physical(a, np.random.default_rng(seed([SSL_SEED, step, "augmentationA"]))),
            norm,
        )
        b = features(
            augment_physical(b, np.random.default_rng(seed([SSL_SEED, step, "augmentationB"]))),
            norm,
        )
        model.train()
        opt.zero_grad(set_to_none=True)
        loss = nt_xent(model(**a), model(**b))
        if not torch.isfinite(loss):
            raise FloatingPointError("Nonfinite SSL loss")
        loss.backward()
        if any(p.grad is not None and not torch.isfinite(p.grad).all() for p in model.parameters()):
            raise FloatingPointError("Nonfinite SSL gradient")
        opt.step()
        history.append(float(loss.detach()))
        if (step + 1) % 128 == 0:
            print("PHASE7_SSL_PROGRESS", family, step + 1, "/", SSL_STEPS, flush=True)
    checkpoint(
        cp,
        dict(
            encoder=model.encoder_state(), projection=model.projection.state_dict(), recipe=recipe
        ),
    )
    new_json(
        report,
        dict(
            recipe=recipe,
            status="COMPLETE",
            checkpoint=str(cp.relative_to(ROOT)),
            checkpoint_sha256=sha(cp),
            history=history,
            completed_steps=SSL_STEPS,
            different_exam_positive_pairs=different,
            total_positive_pairs=SSL_STEPS * SSL_BATCH,
            runtime_seconds=time.monotonic() - started,
            code_labels_read=False,
        ),
    )
    return family


def source_job(family, architecture, outputs, s):
    if family not in VARIANTS:
        raise ValueError("Scratch sources are reused, never retrained")
    if s not in ((15101, 15102, 15103) if outputs == 2 else (101, 202, 303)):
        raise ValueError("Source seed/head outside finite roster")
    runtime_scope()
    torch.set_num_threads(4)
    ssl = RUN / "ssl" / (f"{architecture}_{family}.json")
    r = json.loads(ssl.read_text())
    cp0 = ROOT / r["checkpoint"]
    if sha(cp0) != r["checkpoint_sha256"]:
        raise PermissionError("SSL source changed")
    name = f"{architecture}_{outputs}_{s}_{family}"
    folder = RUN / "sources"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    report = folder / (name + ".json")
    pred = folder / (name + "_fold9.npz")
    cp = folder / (name + ".pt")
    recipe = dict(
        family=family,
        architecture=architecture,
        outputs=outputs,
        seed=s,
        ssl_sha256=sha(cp0),
        code=code_binding(),
    )
    if report.exists():
        old = json.loads(report.read_text())
        if (
            old["recipe"] != recipe
            or sha(cp) != old["checkpoint_sha256"]
            or sha(pred) != old["predictions_sha256"]
        ):
            raise PermissionError("Completed source changed")
        return name
    start = folder / (name + ".started.json")
    if start.exists() or pred.exists() or cp.exists():
        raise FileExistsError("Partial source preserved")
    new_json(start, dict(recipe=recipe, started=time.time()))
    encoder = torch.load(cp0, map_location="cpu", weights_only=True)["encoder"]
    model = initialize(architecture, outputs, s, encoder)
    data = Source(outputs)
    model, p, info = train_source(
        model,
        data,
        s,
        outputs,
        lambda epoch, seconds: print(
            "PHASE7_SOURCE", name, "epoch", epoch, "/50", round(seconds, 1), flush=True
        ),
    )
    array(pred, p=p)
    checkpoint(cp, dict(state=model.state_dict(), normalization=data.stats, recipe=recipe))
    new_json(
        report,
        dict(
            recipe=recipe,
            status="COMPLETE",
            checkpoint=str(cp.relative_to(ROOT)),
            checkpoint_sha256=sha(cp),
            predictions_sha256=sha(pred),
            normalization=data.stats,
            **info,
        ),
    )
    return name


def target_job(family, architecture, domain, s, d, budget, method, mask_index=None):
    if family not in ("scratch", *VARIANTS) or architecture not in ("M4", "flat"):
        raise ValueError("Unregistered model family")
    if method == "oracle" and (
        architecture != "M4"
        or domain not in ("CODE-15%", "Chapman-Ningbo")
        or d != 16101
        or budget != 128
        or mask_index not in range(128)
    ):
        raise ValueError("Outside finite oracle roster")
    if method == "oracle" and mask_index in (0, 127):
        return target_job(
            family, architecture, domain, s, d, budget, "head" if mask_index == 0 else "full"
        )
    scope = runtime_scope()
    torch.set_num_threads(4)
    model, source, cp, source_name = read_source(family, architecture, 2, s, scope)
    t = cached_target(domain)
    name = f"{source_name}__{domain}_d{d}_b{budget}_{method}" + (
        f"_mask{mask_index}" if method == "oracle" else ""
    )
    folder = RUN / "targets"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    report = folder / (name + ".json")
    pred = folder / (name + ".npz")
    if method == "oracle":
        mask = {k: v == "ADAPT" for k, v in mask_dict(mask_index).items()}
        evidence = dict(mask_index=mask_index)
    else:
        mask, evidence = policy_mask(model, architecture, method, s, d, budget)
    recipe = dict(
        family=family,
        architecture=architecture,
        domain=domain,
        source_seed=s,
        draw_seed=d,
        budget=budget,
        method=method,
        mask=mask,
        mask_index=mask_index,
        source_name=source_name,
        source_sha256=sha(cp),
        target_binding=role_binding(t),
        normalization=source["normalization"],
        code=code_binding(),
    )
    if report.exists():
        old = json.loads(report.read_text())
        compatible = same_recipe(old["recipe"], recipe) and allowed(report, old, recipe["code"])
        if (old["recipe"] != recipe and not compatible) or sha(pred) != old["predictions_sha256"]:
            raise PermissionError("Completed target differs")
        return name
    start = folder / (name + ".started.json")
    if start.exists() or pred.exists():
        raise FileExistsError("Partial target preserved")
    reused = False
    if family == "scratch" and method == "full" and domain != "CODE-15%":
        historical = DEV / "targets" / (name + ".json")
        arrays = historical.with_suffix(".npz")
        # Historical names use source_name + full and have exactly this format.
        if historical.exists():
            old = json.loads(historical.read_text())
            if (
                old["recipe"]["source_sha256"] != sha(cp)
                or old["recipe"]["target_bundle"] != t.identity
                or old["normalization"] != source["normalization"]
                or sha(arrays) != old["predictions_sha256"]
            ):
                raise PermissionError("Existing scratch target binding differs")
            with np.load(arrays, allow_pickle=False) as a:
                predictions = {role: a[role].copy() for role in ("A", "B")}
            info = {k: old.get(k) for k in ("state_hash", "history", "fit_seed", "updates")}
            info.update(
                runtime_seconds=0.0,
                reused=True,
                historical_report=str(historical.relative_to(ROOT)),
                historical_report_sha256=sha(historical),
            )
            reused = True
    new_json(start, dict(recipe=recipe, started=time.time(), reused=reused))
    if not reused:
        norm = Normalization(**source["normalization"])
        _, predictions, info = fit(
            model,
            t,
            norm,
            s,
            d,
            budget,
            mask,
            loss_style="masked" if architecture == "M4" else "dense",
        )
        info["reused"] = False
    labels = ("CD_strict",) if domain == "CODE-15%" else ("CD", "STTC")
    metrics = {
        role: measure(t.labels(role), p, [0.5] * len(labels), labels)
        for role, p in predictions.items()
    }
    array(pred, **predictions)
    # Any mid-fit code change invalidates the job, never a silent reuse.
    if recipe["code"] != code_binding():
        raise PermissionError("Code changed during fit")
    new_json(
        report,
        dict(
            recipe=recipe,
            status="COMPLETE",
            predictions_sha256=sha(pred),
            metrics=metrics,
            evidence=evidence,
            **info,
        ),
    )
    print("PHASE7_TARGET_COMPLETE", name, flush=True)
    return name
