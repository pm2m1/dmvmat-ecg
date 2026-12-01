"""Label-blind patient allocation, exact row guards and group-disjoint pool roles."""

import numpy as np

from dmvmat_ecg.phase4.safety import digest

from .contract import BUDGETS, DRAWS


def assign(rows, seed=97101):
    if not rows or len({r["exam_id"] for r in rows}) != len(rows):
        raise ValueError("Missing/duplicate exam IDs")
    if any(not r["patient_id"] for r in rows):
        raise ValueError("Missing patient identity")
    patients = sorted({r["patient_id"] for r in rows})
    order = [patients[i] for i in np.random.default_rng(seed).permutation(len(patients))]
    n_ssl, n_pool = len(patients) * 7 // 10, len(patients) // 10
    groups = dict(
        ssl=order[:n_ssl], pool=order[n_ssl : n_ssl + n_pool], test=order[n_ssl + n_pool :]
    )
    owner = {p: role for role, pp in groups.items() for p in pp}
    exams = {
        role: sorted(r["exam_id"] for r in rows if owner[r["patient_id"]] == role)
        for role in groups
    }
    return dict(
        seed=seed,
        label_blind=True,
        patients=groups,
        exams=exams,
        sha256={role: digest(exams[role]) for role in exams},
    )


class RowGuard:
    def __init__(self, assignment):
        self.allowed = {role: set(assignment["exams"][role]) for role in ("ssl", "pool")}
        self.locked = set(assignment["exams"]["test"])
        if self.allowed["ssl"] & self.allowed["pool"] or self.locked & set.union(
            *self.allowed.values()
        ):
            raise PermissionError("Patient role overlap")

    def check(self, ids, role):
        if role not in self.allowed or not ids:
            raise PermissionError("No locked-test or empty payload request")
        if any(i in self.locked or i not in self.allowed[role] for i in ids):
            raise PermissionError("Outside allowed CODE role")


def pool_roles(rows, seed=97102):
    """One label-blind representative per eligible pool patient, no shared groups.

    Labels are neither parameters nor used by the allocator. Additional exams of
    a selected patient are never inserted into a different role.
    """
    by_patient = {}
    for row in rows:
        by_patient.setdefault(row["patient_id"], []).append(row["exam_id"])
    patients = sorted(by_patient)
    if len(patients) < 1768:
        raise ValueError("Insufficient eligible patients for disjoint draws and A/B")
    representatives = {
        p: min(ids, key=lambda r: (digest([seed, p, r]), r)) for p, ids in by_patient.items()
    }
    episodes = {}
    used = set()
    for d in DRAWS:
        order = sorted(patients, key=lambda p: (digest([seed, d, p]), p))[:256]
        used.update(order)
        for budget in BUDGETS:
            selected = [representatives[p] for p in order[:budget]]
            episodes[f"{d}/B{budget}"] = dict(F=selected[: budget // 2], G=selected[budget // 2 :])
    remaining = sorted(set(patients) - used, key=lambda p: (digest([seed, "validation", p]), p))
    if len(remaining) < 1000:
        raise ValueError("Insufficient A/B patients after every draw exclusion")
    split = dict(
        A=[representatives[p] for p in remaining[:500]],
        B=[representatives[p] for p in remaining[500:1000]],
    )
    return dict(
        episodes=episodes,
        split=split,
        optimization_patients=sorted(used),
        validation_patients=remaining[:1000],
        seed=seed,
    )
