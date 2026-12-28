#!/usr/bin/env python3
"""Extract a candidate secular critical angle from an SBDynT REBOUND archive.

The tested SBDynT helper is sbdynt.tools.read_sa_by_hash:
(flag, a, e, inc, node, arg_peri, M, time).

For each requested coordinate center, this script computes:
theta = (varpi_tp - varpi_Nep) + (Omega_tp - Omega_Nep)
where varpi = Omega + omega.

IMPORTANT:
- This is an osculating-angle diagnostic, not a proof of the filtered g8+s8
  eigenmode phase.
- A bounded angle over a finite interval is only a bounded-angle candidate.
  A longer integration and comparison to filtered planetary secular modes
  are required before claiming libration.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import circmean, circstd, linregress
from sbdynt import tools


def read_orbit(archive: Path, obj_hash: str, center: str):
    result = tools.read_sa_by_hash(
        obj_hash=obj_hash,
        archivefile=str(archive),
        center=center,
    )
    flag, a, e, inc, node, arg_peri, mean_anomaly, time = result
    if flag != 1:
        raise RuntimeError(f"Could not read hash={obj_hash!r} from {archive}")
    return {
        "a": np.asarray(a, dtype=float),
        "e": np.asarray(e, dtype=float),
        "inc": np.asarray(inc, dtype=float),
        "node": np.asarray(node, dtype=float),
        "arg_peri": np.asarray(arg_peri, dtype=float),
        "time": np.asarray(time, dtype=float),
    }


def analyze(archive: Path, particle_hash: str, center: str, outdir: Path):
    tp = read_orbit(archive, particle_hash, center)
    nep = read_orbit(archive, "neptune", center)

    if len(tp["time"]) != len(nep["time"]) or not np.allclose(
        tp["time"], nep["time"], rtol=0, atol=1e-7
    ):
        raise RuntimeError(
            "Particle and Neptune time arrays do not align exactly. "
            "Do not interpolate wrapped angles silently; inspect archive sampling."
        )

    varpi_tp = tp["node"] + tp["arg_peri"]
    varpi_nep = nep["node"] + nep["arg_peri"]
    theta = (varpi_tp - varpi_nep) + (tp["node"] - nep["node"])

    theta_wrapped = np.mod(theta, 2 * np.pi)
    theta_unwrapped = np.unwrap(theta)
    theta_deg = np.degrees(theta_wrapped)
    theta_unwrapped_deg = np.degrees(theta_unwrapped)

    t = tp["time"]
    if len(t) < 3:
        raise RuntimeError("At least three snapshots are required.")

    slope = linregress(t, theta_unwrapped_deg)
    span = float(np.ptp(theta_unwrapped_deg))
    net_drift = float(theta_unwrapped_deg[-1] - theta_unwrapped_deg[0])
    circ_center = float(np.degrees(circmean(theta_wrapped, high=2*np.pi, low=0)))
    circ_sigma = float(np.degrees(circstd(theta_wrapped, high=2*np.pi, low=0)))

    # Conservative finite-baseline labels; do not call bounded candidates
    # confirmed librators.
    if span >= 360.0:
        label = "circulation_observed"
    elif span <= 300.0:
        label = "bounded_over_interval_not_proof"
    else:
        label = "indeterminate"

    outdir.mkdir(parents=True, exist_ok=True)
    safe_hash = "".join(c if c.isalnum() or c in "-_." else "_" for c in particle_hash)
    csv_path = outdir / f"{safe_hash}_{center}_secular_angle.csv"
    pd.DataFrame({
        "time_year": t,
        "theta_wrapped_deg": theta_deg,
        "theta_unwrapped_deg": theta_unwrapped_deg,
        "tp_a_au": tp["a"],
        "tp_e": tp["e"],
        "tp_i_deg": np.degrees(tp["inc"]),
    }).to_csv(csv_path, index=False)

    summary = {
        "archive": str(archive),
        "particle_hash": particle_hash,
        "planet_hash": "neptune",
        "coordinate_center": center,
        "angle_definition": "(varpi_tp-varpi_neptune)+(Omega_tp-Omega_neptune)",
        "snapshots": int(len(t)),
        "time_start_year": float(t[0]),
        "time_end_year": float(t[-1]),
        "duration_year": float(t[-1] - t[0]),
        "wrapped_circular_center_deg": circ_center,
        "wrapped_circular_std_deg": circ_sigma,
        "unwrapped_span_deg": span,
        "net_unwrapped_drift_deg": net_drift,
        "linear_drift_deg_per_year": float(slope.slope),
        "linear_drift_arcsec_per_year": float(slope.slope * 3600.0),
        "linear_fit_r_squared": float(slope.rvalue**2),
        "finite_interval_diagnostic": label,
        "warning": (
            "Osculating Neptune angles are a proxy for the relevant planetary "
            "secular eigenmode phase. Bounded motion over a finite baseline is "
            "not proof of resonant libration. Compare filtered planetary modes "
            "and extend borderline integrations."
        ),
        "csv_output": str(csv_path),
    }
    json_path = outdir / f"{safe_hash}_{center}_secular_angle_summary.json"
    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    parser.add_argument("--particle-hash", required=True)
    parser.add_argument("--center", choices=["bary", "helio", "both"], default="both")
    parser.add_argument("--outdir", type=Path, default=Path("secular-angle-results"))
    args = parser.parse_args()

    centers = ["bary", "helio"] if args.center == "both" else [args.center]
    results = [
        analyze(args.archive, args.particle_hash, center, args.outdir)
        for center in centers
    ]
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
