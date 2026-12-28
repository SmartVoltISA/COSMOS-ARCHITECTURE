#!/usr/bin/env python3
"""Audit Ω-SOLAR pooled frequency results against the three source-grid strata.

Run:
  python ANALYSIS/OMEGA-SOLAR/audit_ctno_grid_strata.py /path/to/ctno_grid_pe.csv --outdir results/strata_audit

Dependencies: pandas, numpy, scipy.
The row ranges are documented in the source Transfer Function Demo notebook.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr, pearsonr

GAPS_AU = (43.67, 42.275, 44.5, 47.78, 41.05)
STRATA = {
    "full_classical": (0, 398100),
    "cold_classical": (398100, 447900),
    "cold_inner_main_kernel": (447900, 497950),
}
REFERENCES = (-0.018, -0.0175, -0.017, -0.0165, -0.016)
TOLERANCES = (0.0025, 0.005, 0.01)


def partial_rank_corr(d: pd.DataFrame) -> float:
    if len(d) < 10:
        return float("nan")
    x = rankdata(d["I_deg"].to_numpy())
    y = rankdata(d["F"].to_numpy())
    z = np.column_stack([
        np.ones(len(d)),
        rankdata(d["PropSMA"].to_numpy()),
        rankdata(d["PropEcc"].to_numpy()),
    ])
    rx = x - z @ np.linalg.lstsq(z, x, rcond=None)[0]
    ry = y - z @ np.linalg.lstsq(z, y, rcond=None)[0]
    return float(pearsonr(rx, ry).statistic)


def select(d: pd.DataFrame) -> pd.DataFrame:
    d = d.copy()
    d["I_deg"] = np.degrees(np.arcsin(d["PropSinI"].clip(-1, 1)))
    d["F"] = d["g"] + d["s"]
    numeric = d.select_dtypes(include=[np.number])
    finite = np.isfinite(numeric).all(axis=1)
    physical = (
        finite
        & (d["PropSMA"] > 0)
        & d["PropEcc"].between(0, 1, inclusive="left")
        & d["PropSinI"].between(0, 1)
    )
    quality = (
        physical
        & (d["PropSMA_err"] < 0.1)
        & (d["PropEcc_err"] < 0.05)
        & (d["PropSinI_err"] < 0.02)
        & (d["g_err"] < 0.1)
        & (d["s_err"] < 0.1)
    )
    region = (
        quality
        & d["PropSMA"].between(42.3, 44.5)
        & d["PropEcc"].between(0, 0.1)
        & d["I_deg"].between(0, 10)
    )
    excluded = np.logical_or.reduce([
        np.abs(d["PropSMA"].to_numpy() - c) <= 0.05 for c in GAPS_AU
    ])
    return d.loc[region & ~excluded].copy()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv", type=Path)
    p.add_argument("--outdir", type=Path, default=Path("results/strata_audit"))
    args = p.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)

    raw = pd.read_csv(args.csv, index_col=0)
    if len(raw) != 497950:
        raise ValueError(
            f"Expected 497,950 rows for documented source ranges; found {len(raw)}. "
            "Verify the exact source file/version before using row-based strata."
        )

    summary, bins, sweep = [], [], []
    for name, (start, stop) in STRATA.items():
        part = raw.iloc[start:stop].copy()
        d = select(part)
        rho = float(spearmanr(d["I_deg"], d["F"]).statistic) if len(d) > 2 else float("nan")
        summary.append({
            "stratum": name,
            "source_rows": len(part),
            "selected_rows": len(d),
            "spearman_I_vs_g_plus_s": rho,
            "partial_rank_corr_control_a_e": partial_rank_corr(d),
            "median_g_plus_s": float(d["F"].median()) if len(d) else float("nan"),
        })

        edges = np.arange(0, 10.0001, 0.25)
        for lo, hi in zip(edges[:-1], edges[1:]):
            q = d.loc[d["I_deg"].ge(lo) & d["I_deg"].lt(hi)]
            row = {
                "stratum": name, "I_lo_deg": lo, "I_hi_deg": hi,
                "n": len(q),
                "median_g_plus_s": float(q["F"].median()) if len(q) else np.nan,
            }
            for ref in REFERENCES:
                for tol in TOLERANCES:
                    key = f"ref_{ref:.4f}_tol_{tol:.4f}"
                    row[key] = (
                        float((np.abs(q["F"] - ref) < tol).mean())
                        if len(q) else np.nan
                    )
            bins.append(row)

        for ref in REFERENCES:
            for tol in TOLERANCES:
                near = np.abs(d["F"] - ref) < tol
                sweep.append({
                    "stratum": name, "reference_g8_plus_s8": ref,
                    "tolerance_arcsec_yr": tol,
                    "n": len(d), "near_n": int(near.sum()),
                    "near_fraction": float(near.mean()) if len(d) else np.nan,
                })

    pd.DataFrame(summary).to_csv(args.outdir / "strata_summary.csv", index=False)
    pd.DataFrame(bins).to_csv(args.outdir / "strata_inclination_bins.csv", index=False)
    pd.DataFrame(sweep).to_csv(args.outdir / "strata_reference_sensitivity.csv", index=False)
    print(pd.DataFrame(summary).to_string(index=False))


if __name__ == "__main__":
    main()
