"""Explicit ECG adaptations; never claim missing upstream modules were verified."""

import torch
from torch import nn

from dmvmat_ecg.models.networks import (
    CNNEncoder,
    FiveViewECG,
    FlatCNN,
    ReferenceXResNet,
    fusion,
    seed_all,
)


class Shallow(nn.Module):
    def __init__(self):
        super().__init__()
        self.temporal = nn.Conv2d(1, 40, (1, 10))
        self.spatial = nn.Conv2d(40, 40, (12, 1), bias=False)
        self.bn = nn.BatchNorm2d(40)
        self.pool = nn.AvgPool2d((1, 75), stride=(1, 15))
        self.dropout = nn.Dropout(0.5)

    def forward(self, x):
        z = self.bn(self.spatial(self.temporal(x.unsqueeze(1)))).square()
        return self.dropout(self.pool(z).clamp_min(1e-6).log()).flatten(1)


class Deep(nn.Module):
    def __init__(self):
        super().__init__()
        self.first = nn.Sequential(
            nn.Conv2d(1, 25, (1, 10)),
            nn.Conv2d(25, 25, (12, 1), bias=False),
            nn.BatchNorm2d(25),
            nn.ELU(),
        )
        layers = []
        for ni, no in ((25, 50), (50, 100), (100, 200)):
            layers += [
                nn.Dropout(0.5),
                nn.Conv2d(ni, no, (1, 10), bias=False),
                nn.BatchNorm2d(no),
                nn.ELU(),
                nn.MaxPool2d((1, 3), stride=(1, 3)),
            ]
        self.rest = nn.Sequential(*layers)

    def forward(self, x):
        return self.rest(self.first(x.unsqueeze(1))).flatten(1)


class PaperDesignECG(nn.Module):
    """User-specified branch order; remaining paper-fidelity checks are explicit."""

    def __init__(self, outputs):
        super().__init__()
        self.G1 = Shallow()
        self.G2 = Deep()
        self.prediction_head = nn.Linear(2480 + 6400, outputs)

    def representations(self, wave, rhythm=None, spectrum=None):
        return dict(G1=self.G1(wave), G2=self.G2(wave))

    def selectable_modules(self):
        return dict(G1=self.G1, G2=self.G2)

    def forward(self, wave, rhythm=None, spectrum=None):
        z = self.representations(wave)
        return self.prediction_head(torch.cat(list(z.values()), dim=1))


class ResidualScale(nn.Module):
    def __init__(self, inputs, width=42, bottleneck=13):
        super().__init__()
        if width % 3:
            raise ValueError("Three equal parallel branches required")
        self.down = nn.Sequential(
            nn.Conv1d(inputs, width, 7, stride=2, padding=3, bias=False),
            nn.BatchNorm1d(width),
            nn.ReLU(),
        )
        self.bottleneck = nn.Conv1d(width, bottleneck, 1, bias=False)
        self.branches = nn.ModuleList(
            nn.Conv1d(bottleneck, width // 3, k, padding=k // 2, bias=False) for k in (3, 9, 21)
        )
        self.bn = nn.BatchNorm1d(width)

    def forward(self, x):
        shortcut = self.down(x)
        z = self.bottleneck(shortcut)
        z = self.bn(torch.cat([branch(z) for branch in self.branches], dim=1))
        return torch.relu(z + shortcut)


class MultiScaleEncoder(nn.Module):
    def __init__(self, inputs, width=42):
        super().__init__()
        self.features = nn.Sequential(ResidualScale(inputs, width), ResidualScale(width, width))
        self.project = nn.Sequential(nn.Linear(2 * width, 64), nn.ReLU(), nn.LayerNorm(64))

    def forward(self, x):
        z = self.features(x)
        return self.project(torch.cat([z.mean(-1), z.amax(-1)], dim=1))


class LeadViews(nn.Module):
    def __init__(self, stage, outputs):
        super().__init__()
        if stage not in (1, 2, 3, 4, 5):
            raise ValueError("Only the finite M1–M5 ladder is allowed")
        self.stage = stage
        self.nviews = 3 if stage == 1 else 4 if stage == 2 else 5
        encoder = MultiScaleEncoder if stage == 5 else CNNEncoder
        for i, channels in enumerate((6, 3, 3, 3, 12)[: self.nviews], 1):
            setattr(self, f"view_{i}", encoder(channels))
        if stage >= 4:
            self.fusion_1 = fusion(320, 128)
            self.fusion_2 = fusion(128, 64)
        self.prediction_head = nn.Linear(64 if stage >= 4 else 64 * self.nviews, outputs)

    def selectable_modules(self):
        names = [f"view_{i}" for i in range(1, self.nviews + 1)]
        if self.stage >= 4:
            names += ["fusion_1", "fusion_2"]
        return {name: getattr(self, name) for name in names}

    def representations(self, wave, rhythm=None, spectrum=None):
        arrays = [wave[:, :6], wave[:, 6:9], wave[:, 9:12], rhythm, spectrum]
        z = {}
        for i, x in enumerate(arrays[: self.nviews], 1):
            if x is None:
                raise ValueError("A required view is missing")
            z[f"view_{i}"] = getattr(self, f"view_{i}")(x)
        if self.stage >= 4:
            z["fusion_1"] = self.fusion_1(torch.cat(list(z.values()), dim=1))
            z["fusion_2"] = self.fusion_2(z["fusion_1"])
        return z

    def forward(self, wave, rhythm=None, spectrum=None):
        z = self.representations(wave, rhythm, spectrum)
        combined = z["fusion_2"] if self.stage >= 4 else torch.cat(list(z.values()), dim=1)
        return self.prediction_head(combined)


def build(variant, outputs, seed):
    if outputs not in (2, 5):
        raise ValueError("Only two transfer or five PTB classes")
    seed_all(seed)
    if variant == "flat":
        model = TransferFlat()
        if outputs == 2:
            model.prediction_head = nn.Linear(64, 2)
        return model
    if variant == "xresnet" and outputs == 5:
        return ReferenceXResNet()
    if variant == "base":
        return PaperDesignECG(outputs)
    if variant == "M4":
        # Preserve construction/RNG/state-key parity with the report model.
        model = FiveViewECG()
        if outputs == 2:
            model.prediction_head = nn.Linear(64, 2)
        return model
    if variant in ("M1", "M2", "M3", "M5"):
        return LeadViews(int(variant[1:]), outputs)
    raise ValueError("Unregistered Phase 6 architecture")


class TransferFlat(FlatCNN):
    def representations(self, wave, rhythm=None, spectrum=None):
        z = dict(encoder=self.encoder(wave))
        z["fusion_1"] = self.fusion_1(z["encoder"])
        z["fusion_2"] = self.fusion_2(z["fusion_1"])
        return z

    def selectable_modules(self):
        return {n: getattr(self, n) for n in ("encoder", "fusion_1", "fusion_2")}


def parameter_counts():
    return {
        name: {str(n): sum(p.numel() for p in build(name, n, 101).parameters()) for n in (5, 2)}
        for name in ("base", "M1", "M2", "M3", "M4", "M5")
    }
