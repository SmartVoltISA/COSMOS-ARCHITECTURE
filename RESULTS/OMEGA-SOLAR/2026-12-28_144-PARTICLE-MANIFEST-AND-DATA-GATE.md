# Ω-SOLAR — 144-particle sample manifest built from the supplied catalogue

**Date:** 2026-12-28  
**Status:** SAMPLE SELECTION COMPLETE; PHYSICAL INTEGRATION BLOCKED BY MISSING INITIAL-STATE FIELDS.

## Source validation

- Supplied archive: `ctno_grid_pe_csv (1).zip`
- CSV: `ctno_grid_pe.csv`
- Rows: 497,950
- Columns: 21
- CSV SHA-256: `29c10a417f1d9d57ef438f27495cc679f59d353cae972c50f81d4f778e133efd`
- The 21 columns include osculating `OscSMA`, `OscEcc`, `OscInc`, `OscAOP`, `OscLAN`; proper elements and uncertainties; and proper frequencies `g`, `s`.

## Reproduced filter counts

| Stage | Rows |
|---|---:|
| Input | 497,950 |
| Finite numeric values | 497,950 |
| Physically valid proper elements | 287,973 |
| Nominal quality filters | 261,226 |
| Target region (42.3–44.5 au, e 0–0.1, I_free 0–10°) | 44,828 |
| After ±0.05 au resonance-gap masks | 41,614 |

Filters:
- `PropSMA_err < 0.1`
- `PropEcc_err < 0.05`
- `PropSinI_err < 0.02`
- `g_err < 0.1`
- `s_err < 0.1`
- `I_free = degrees(arcsin(PropSinI))`
- Gap centers: 43.67, 42.275, 44.5, 47.78, 41.05 au; half-width 0.05 au.

## Selection design

Random seed: **20261228**.

Three inclination groups:
- Peak: 6.125–6.375°.
- Lower control: 5.5–5.875°.
- Upper control: 6.625–6.875°.

Each group was stratified by:
- semimajor axis: 42.3–43.0, 43.0–43.7, 43.7–44.5 au;
- proper eccentricity: 0–0.05 and 0.05–0.10.

Eight particles were selected randomly without replacement from each of the 18 populated strata: 48 per inclination group, 144 total. Source row IDs are unique. The full selected elements are retained in the companion CSV manifest; the compact ID/stratum list is in `2026-12-28_particle_ids_144.csv`.

## Sample check against the catalogue frequency pattern

Using the working reference (-0.017) arcsec/year:

| Group | Catalogue N | Sample N | Catalogue median g+s | Sample median g+s | Sample within ±0.005 |
|---|---:|---:|---:|---:|---:|
| Peak | 1,514 | 48 | −0.01869 | −0.01865 | 95.8% |
| Lower control | 722 | 48 | −0.01461 | −0.01432 | 66.7% |
| Upper control | 1,252 | 48 | −0.02082 | −0.02063 | 43.8% |

Units of g+s are taken from the catalogue convention used in the preceding analysis (arcsec/year). These are sample-description checks only; frequency proximity is not a libration test.

## Critical data limitation

The CSV does **not** contain an `OscM` / mean-anomaly column, an explicit reference epoch, or the planetary initial state (positions and velocities). It therefore does not provide enough information by itself to reconstruct the complete six-dimensional initial conditions and reproduce the original integrations.

The selected `OscSMA`, `OscEcc`, `OscInc`, `OscAOP`, and `OscLAN` values are preserved, but we will not invent mean anomalies, epoch, or planetary states. The manifest is reproducible as a catalogue selection, **not yet an integration-ready initial-condition file**.

The SBDynT paper describes the synthetic grid as a three-dimensional sample in osculating a/e/i, and explicitly notes that a full sampling of ω, Ω, and M would be a higher-dimensional design. The grid integrations were 150 Myr with outputs every 50,000 years. This is distinct from the separate discussion of long-period resonant evolution, where some objects require much longer baselines.

## Timescale reconciliation — keep both published statements visible

The newer TNO secular-evolution paper describes cold-classical evolution on a timescale of about 66 Myr. The SBDynT methods paper separately reports:
- (g_8+s_8approx -0.017''/yr), corresponding to about 74.99 Myr in its frequency table;
- a broader description of Neptune's combined (g_8+s_8) precession as about 70 Myr.

The exact arithmetic is:
[
T = rac{360	imes3600}{|f|}.
]
Thus (-0.017''/yr) corresponds to about 74.99 Myr, not 66 Myr. These are different published approximations/contexts and must not be silently collapsed into one fixed number. The actual planetary phase should be extracted from a consistent planetary integration and compared with the relevant filtered secular mode.

## Stage gates

| Gate | Status |
|---|---|
| Catalogue integrity and hash | PASSED |
| Filter reproduction | PASSED |
| Reproducible 144-particle manifest | PASSED |
| Exact six-dimensional initial conditions | BLOCKED — mean anomaly and epoch absent |
| Planetary initial state | BLOCKED — not in catalogue |
| REBOUND pilot integration | NOT STARTED |
| Archive readback and critical-angle series | NOT STARTED |
| Libration/circulation and robustness | NOT STARTED |

## Next required input

A source archive or companion data file containing the original particle initial conditions (including mean anomaly and epoch), plus the planetary initial state / original REBOUND Simulationarchive. If unavailable, we can design a new controlled experiment, but its initial phases and epoch must be explicitly specified and it will be a new experiment rather than an exact reproduction of the published grid.

## References

- Spencer et al., *On the Secular Evolution of Inclinations among the Classical Belt Trans-Neptunian Objects*, DOI: 10.3847/1538-3881/aeca19.
- Spencer et al., *Small Body Dynamics with SBDynT: Proper Elements and Chaos Analysis*, DOI: 10.3847/1538-3881/ae581c.
- Synthetic catalogue: Zenodo DOI 10.5281/zenodo.22285391.
