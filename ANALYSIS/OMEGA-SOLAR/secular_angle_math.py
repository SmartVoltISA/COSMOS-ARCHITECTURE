"""Pure mathematical helpers for the candidate secular critical angle."""
import numpy as np


def critical_angle(varpi_tp, node_tp, varpi_planet, node_planet):
    """Return theta=(varpi-varpi_p)+(Omega-Omega_p), in radians."""
    return (np.asarray(varpi_tp) - np.asarray(varpi_planet)) + (
        np.asarray(node_tp) - np.asarray(node_planet)
    )


def classify_angle(theta_rad):
    """Conservative finite-window diagnostic; bounded is not proof of resonance."""
    unwrapped = np.unwrap(np.asarray(theta_rad, dtype=float))
    span_deg = float(np.degrees(np.ptp(unwrapped)))
    if span_deg >= 360.0:
        label = "circulation_observed"
    elif span_deg <= 300.0:
        label = "bounded_over_interval_not_proof"
    else:
        label = "indeterminate"
    return label, span_deg, unwrapped


def period_myr_from_frequency(freq_arcsec_per_year):
    """Full 360-degree period for a nonzero angular rate in arcsec/year."""
    if freq_arcsec_per_year == 0:
        return float("inf")
    return 360.0 * 3600.0 / abs(freq_arcsec_per_year) / 1e6
