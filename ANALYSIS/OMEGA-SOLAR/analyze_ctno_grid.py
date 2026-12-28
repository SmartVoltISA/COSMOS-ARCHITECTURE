#!/usr/bin/env python3
"""Reproduce the Ω-SOLAR synthetic TNO frequency analysis.

Input: ctno_grid_pe.csv from Zenodo DOI 10.5281/zenodo.22285391.
Dependencies: pandas, numpy, scipy.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr, pearsonr

GAPS_AU = (43.67, 42.275, 44.5, 47.78, 41.05)
REFERENCE_G8_S8 = -0.017  # arcsec/year; working value used in the paper comparison


def partial_rank_correlation(df: pd.DataFrame) -> float:
    x = rankdata(df["I_deg"].to_numpy())
    y = rankdata(df["F"].to_numpy())
    z = np.column_stack([
        np.ones(len(df)),
        rankdata(df["PropSMA"].to_numpy()),
        rankdata(df["PropEcc"].to_numpy()),
    ])
    rx = x - z @ np.linalg.lstsq(z, x, rcond=None)[0]
    ry = y - z @ np.linalg.lstsq(z, y, rcond=None)[0]
    return float(pearsonr(rx, ry).statistic)


def build_sample(df: pd.DataFrame, limits=(0.1, 0.05, 0.02, 0.1, 0.1)) -> pd.DataFrame:
    sma_err, ecc_err, sini_err, g_err, s_err = limits
    d = df.copy()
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
        & (d["PropSMA_err"] < sma_err)
        & (d["PropEcc_err"] < ecc_err)
        & (d["PropSinI_err"] < sini_err)
        & (d["g_err"] < g_err)
        & (d["s_err"] < s_err)
    )
    region = (
        quality
        & d["PropSMA"].between(42.3, 44.5)
        & d["PropEcc"].between(0, 0.1)
        & d["I_deg"].between(0, 10)
    )
    excluded = np.logical_or.reduce([
        np.abs(d["PropSMA"].to_numpy() - center) <= 0.05
        for center in GAPS_AU
    ])
    return d.loc[region & ~excluded].copy()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", type=Path)
    ap.add_argument("--outdir", type=Path, default=Path("results"))
    args = ap.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)

    raw = pd.read_csv(args.csv)
    sample = build_sample(raw)

    inclination_bins = [(0, 2), (2, 4), (4, 5), (5, 6),
                        (6, 7), (7, 8), (8, 9), (9, 10)]
    summaries = []
    for lo, hi in inclination_bins:
        q = sample.loc[(sample["I_deg"] >= lo) & (sample["I_deg"] < hi)]
        near005 = np.abs(q["F"] - REFERENCE_G8_S8) < 0.005
        near01 = np.abs(q["F"] - REFERENCE_G8_S8) < 0.01
        summaries.append({
            "inclination_deg": f"{lo}-{hi}",
            "n": int(len(q)),
            "median_g_plus_s_arcsec_yr": float(q["F"].median()),
            "near_reference_pm_0.005_n": int(near005.sum()),
            "near_reference_pm_0.005_fraction": float(near005.mean()),
            "near_reference_pm_0.01_fraction": float(near01.mean()),
        })
    pd.DataFrame(summaries).to_csv(
        args.outdir / "inclination_frequency_summary.csv", index=False
    )

    # 0.2 au x 1 degree map; only cells with at least 20 particles are retained.
    a_edges = np.arange(42.3, 44.5001, 0.2)
    i_edges = np.arange(0, 10.0001, 1.0)
    map_rows = []
    for ai in range(len(a_edges) - 1):
        for ii in range(len(i_edges) - 1):
            q = sample.loc[
                sample["PropSMA"].ge(a_edges[ai])
                & sample["PropSMA"].lt(a_edges[ai + 1])
                & sample["I_deg"].ge(i_edges[ii])
                & sample["I_deg"].lt(i_edges[ii + 1])
            ]
            if len(q) >= 20:
                detuning = q["F"] - REFERENCE_G8_S8
                map_rows.append({
                    "a_lo_au": a_edges[ai],
                    "a_hi_au": a_edges[ai + 1],
                    "I_lo_deg": i_edges[ii],
                    "I_hi_deg": i_edges[ii + 1],
                    "n": int(len(q)),
                    "median_g_plus_s": float(q["F"].median()),
                    "median_detuning": float(detuning.median()),
                    "fraction_abs_detuning_lt_0.005": float((detuning.abs() < 0.005).mean()),
                    "fraction_abs_detuning_lt_0.01": float((detuning.abs() < 0.01).mean()),
                })
    pd.DataFrame(map_rows).to_csv(args.outdir / "a_i_frequency_map.csv", index=False)

    broad_a = [(42.3, 43.0), (43.0, 43.7), (43.7, 44.5)]
    broad_rows = []
    for alo, ahi in broad_a:
        for lo, hi in inclination_bins:
            q = sample.loc[
                sample["PropSMA"].ge(alo) & sample["PropSMA"].lt(ahi)
                & sample["I_deg"].ge(lo) & sample["I_deg"].lt(hi)
            ]
            if len(q):
                detuning = q["F"] - REFERENCE_G8_S8
                broad_rows.append({
                    "a_band_au": f"{alo:.1f}-{ahi:.1f}",
                    "I_band_deg": f"{lo}-{hi}",
                    "n": int(len(q)),
                    "median_g_plus_s": float(q["F"].median()),
                    "fraction_abs_detuning_lt_0.005": float((detuning.abs() < 0.005).mean()),
                })
    pd.DataFrame(broad_rows).to_csv(
        args.outdir / "broad_a_inclination_summary.csv", index=False
    )

    metadata = {
        "input_rows": int(len(raw)),
        "sample_rows": int(len(sample)),
        "spearman_I_vs_g_plus_s": float(spearmanr(sample["I_deg"], sample["F"]).statistic),
        "partial_rank_correlation_control_a_e": partial_rank_correlation(sample),
        "reference_g8_plus_s8_arcsec_per_year": REFERENCE_G8_S8,
        "resonance_gap_centers_au": list(GAPS_AU),
        "nominal_quality_limits": {
            "PropSMA_err_au": 0.1,
            "PropEcc_err": 0.05,
            "PropSinI_err": 0.02,
            "g_err_arcsec_per_year": 0.1,
            "s_err_arcsec_per_year": 0.1,
        },
        "selection": {
            "PropSMA_au": [42.3, 44.5],
            "PropEcc": [0, 0.1],
            "I_free_deg": [0, 10],
            "resonance_gap_half_width_au": 0.05,
        },
        "interpretation": "Frequency proximity is not proof of resonant libration; angle histories are required.",
    }
    (args.outdir / "analysis_metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
