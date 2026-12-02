import numpy as np

from dmvmat_ecg.phase9c.diagnosis import ig_lead_shares, positive_runs
from dmvmat_ecg.phase9c.statistics import SharedPatients


def test_signed_share_uses_total_absolute_mass_not_cancelling_net():
    ig = np.zeros((1, 1, 12, 10))
    ig[:, :, 0] = 1
    ig[:, :, 1] = -1
    absolute, signed = ig_lead_shares(ig)
    np.testing.assert_allclose(absolute.sum(-1), 1)
    np.testing.assert_allclose(signed[0, 0, :2], [0.5, -0.5])
    assert signed.sum() == 0 and np.isfinite(signed).all()
    a, b = ig_lead_shares(np.zeros_like(ig))
    assert np.isnan(a).all() and np.isnan(b).all()


def test_norm_minus_itself_has_zero_interval_with_shared_patients():
    boot = SharedPatients(np.array([1, 1, 2, 3]))
    values = np.array(
        [
            [[1.0, 2.0], [3.0, 4.0], [2.0, 5.0], [np.nan, np.nan]],
            [[3.0, 4.0], [5.0, 6.0], [2.0, 5.0], [np.nan, np.nan]],
        ]
    )
    observed = boot.observations(values)
    np.testing.assert_allclose(observed[:2], [[3, 4], [2, 5]])
    result = boot.contrast(observed, observed)
    np.testing.assert_array_equal(result["difference"], 0)
    np.testing.assert_array_equal(result["CI95_low"], 0)
    np.testing.assert_array_equal(result["CI95_high"], 0)


def test_pointwise_positive_runs_do_not_bridge_null_samples():
    runs = positive_runs(dict(CI95_low=np.array([-1, 1, 2, 0, 3, np.nan])))
    assert [r.tolist() for r in runs] == [[1, 2], [4]]
