import unittest
import numpy as np
from scipy.stats import linregress
from secular_angle_math import critical_angle, classify_angle, period_myr_from_frequency


class SecularAngleMathTests(unittest.TestCase):
    def test_derivative_matches_g_plus_s_minus_planet_modes(self):
        t = np.linspace(0.0, 150e6, 30001)
        arcsec_to_rad = np.pi / (180.0 * 3600.0)
        g, s, g8, s8 = -0.010, -0.007, 0.006, -0.023
        varpi = (g * arcsec_to_rad) * t + 0.4
        node = (s * arcsec_to_rad) * t + 1.2
        varpi8 = (g8 * arcsec_to_rad) * t - 0.3
        node8 = (s8 * arcsec_to_rad) * t + 0.8
        theta = critical_angle(varpi, node, varpi8, node8)
        slope = linregress(t, np.unwrap(theta)).slope / arcsec_to_rad
        self.assertAlmostEqual(slope, g + s - g8 - s8, places=9)

    def test_bounded_periodic_angle_is_only_candidate(self):
        t = np.linspace(0, 10, 1001)
        theta = np.deg2rad(45.0) + np.deg2rad(70.0) * np.sin(2*np.pi*t/3.0)
        label, span, _ = classify_angle(theta)
        self.assertEqual(label, "bounded_over_interval_not_proof")
        self.assertLess(span, 300.0)

    def test_full_turn_is_circulation(self):
        theta = np.deg2rad(np.linspace(0, 400, 1001))
        label, span, _ = classify_angle(theta)
        self.assertEqual(label, "circulation_observed")
        self.assertGreaterEqual(span, 360.0)

    def test_frequency_period_consistency(self):
        self.assertAlmostEqual(period_myr_from_frequency(0.017), 76.2352941176, places=8)
        self.assertAlmostEqual(period_myr_from_frequency(360*3600/(66e6)), 66.0, places=8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
