#!/usr/bin/env python3
"""Rebuild the Ω-SOLAR 144-particle stratified manifest from ctno_grid_pe.csv."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 20261228
GAPS_AU = (43.67, 42.275, 44.5, 47.78, 41.05)
GROUPS = {
    "peak": (6.125, 6.375),
    "lower_control": (5.5, 5.875),
    "upper_control": (6.625, 6.875),
}
A_BANDS = (
    ("a_42.3_43.0", 42.3, 43.0),
    ("a_43.0_43.7", 43.0, 43.7),
    ("a_43.7_44.5", 43.7, 44.5),
)
E_BANDS = (("e_0_0.05", 0.0, 0.05), ("e_0.05_0.10", 0.05, 0.10))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", type=Path)
    ap.add_argument("--outdir", type=Path, default=Path("manifest"))
    args = ap.parse_args()
    raw = pd.read_csv(args.csv)
    raw["source_row_id"] = raw["Unnamed: 0"].astype(int)
    raw["I_free_deg"] = np.degrees(np.arcsin(raw["PropSinI"].clip(-1, 1)))
    numeric = raw.select_dtypes(include=[np.number])
    finite = np.isfinite(numeric).all(axis=1)
    physical = (finite & (raw.PropSMA > 0)
                & raw.PropEcc.between(0, 1, inclusive="left")
                & raw.PropSinI.between(0, 1))
    quality = (physical & (raw.PropSMA_err < 0.1)
               & (raw.PropEcc_err < 0.05)
               & (raw.PropSinI_err < 0.02)
               & (raw.g_err < 0.1) & (raw.s_err < 0.1))
    region = (quality & raw.PropSMA.between(42.3, 44.5)
              & raw.PropEcc.between(0, 0.1)
              & raw.I_free_deg.between(0, 10))
    excluded = np.logical_or.reduce([
        np.abs(raw.PropSMA.to_numpy() - center) <= 0.05
        for center in GAPS_AU
    ])
    eligible = raw.loc[region & ~excluded]
    rng = np.random.default_rng(SEED)
    parts, strata = [], []
    for group, (ilo, ihi) in GROUPS.items():
        gdf = eligible[(eligible.I_free_deg >= ilo) & (eligible.I_free_deg < ihi)]
        for aname, alo, ahi in A_BANDS:
            for ename, elo, ehi in E_BANDS:
                cell = gdf[(gdf.PropSMA >= alo) & (gdf.PropSMA < ahi)
                           & (gdf.PropEcc >= elo) & (gdf.PropEcc < ehi)]
                if len(cell) < 8:
                    raise RuntimeError(f"Underfilled stratum: {group}/{aname}/{ename}")
                selected_idx = rng.choice(cell.index.to_numpy(), 8, replace=False)
                part = raw.loc[selected_idx].copy()
                part["sample_group"] = group
                part["a_stratum"] = aname
                part["e_stratum"] = ename
                parts.append(part)
                strata.append({"group": group, "a_band": aname,
                               "e_band": ename, "eligible_n": len(cell),
                               "selected_n": 8})
    manifest = pd.concat(parts, ignore_index=True)
    if len(manifest) != 144 or manifest["Unnamed: 0"].nunique() != 144:
        raise RuntimeError("Manifest count/uniqueness validation failed")
    cols = ["Unnamed: 0", "sample_group", "a_stratum", "e_stratum",
            "OscSMA", "OscEcc", "OscInc", "OscAOP", "OscLAN",
            "PropSMA", "PropEcc", "PropSinI", "PropAOP", "PropLAN",
            "PropSMA_err", "PropEcc_err", "PropSinI_err", "g", "s",
            "g_err", "s_err"]
    manifest = manifest[cols].rename(columns={"Unnamed: 0": "source_row_id"})
    manifest = manifest.sort_values(
        ["sample_group", "a_stratum", "e_stratum", "source_row_id"])
    args.outdir.mkdir(parents=True, exist_ok=True)
    manifest.to_csv(args.outdir / "particle_manifest_144.csv", index=False)
    manifest[["source_row_id", "sample_group", "a_stratum", "e_stratum"]].to_csv(
        args.outdir / "particle_ids_144.csv", index=False)
    metadata = {
        "seed": SEED, "input_rows": len(raw), "eligible_rows": len(eligible),
        "selected_rows": len(manifest), "strata": strata,
        "missing_for_integration": ["OscM / mean anomaly", "reference epoch",
                                    "planetary initial state"],
    }
    (args.outdir / "manifest_metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8")
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
