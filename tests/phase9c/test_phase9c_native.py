import numpy as np


def test_local_validation_concordance_kernel_matches_known_orderings(tmp_path, monkeypatch):
    from dmvmat_ecg.phase9c import statistics

    monkeypatch.setattr(statistics, "RUN", tmp_path)
    statistics.native.cache_clear()
    event = np.array([True, True, False, True])
    time = np.array([1.0, 2.0, 3.0, 4.0])
    for risk, expected in (
        (np.array([4.0, 3.0, 2.0, 1.0]), 1.0),
        (np.array([1.0, 2.0, 3.0, 4.0]), 0.0),
        (np.ones(4), 0.5),
    ):
        f = statistics.WeightedC(event, time, risk)
        assert f(np.ones(4)) == expected
    statistics.native.cache_clear()
