# Ω-SOLAR — pilot-run status and mathematical validation

**Date:** 2026-12-28  
**Status:** MATHEMATICAL UNIT TESTS PASSED; PHYSICAL INTEGRATION BLOCKED BY INPUT DATA AVAILABILITY.

## 1. Work executed in this continuation

1. Reopened and audited the committed extraction utility and integration protocol.
2. Separated the critical-angle calculation and finite-window classification into pure functions in `ANALYSIS/OMEGA-SOLAR/secular_angle_math.py`.
3. Wired those helpers into `extract_secular_angle.py`; the REBOUND/SBDynT import is now lazy, so the mathematical helpers can be tested without installing the N-body stack.
4. Added `test_secular_angle_math.py` and executed the test suite locally.

### Test result

Command:
```bash
python -m unittest -v
```

Result: **4 tests passed**.

Tests cover:
- the derivative identity \(\dot\theta=g+s-g_8-s_8\) for analytic linear-angle histories;
- a bounded periodic angle being labelled only `bounded_over_interval_not_proof`;
- a full 400-degree sweep being labelled `circulation_observed`;
- consistency of frequency-to-period conversion.

These are mathematical/unit tests on analytic arrays. They are **not** tests on a real REBOUND Simulationarchive and do not demonstrate resonance in any TNO.

## 2. Frequency/period consistency audit

For a frequency expressed in arcseconds per year, the full 360-degree period is:

\[
T_{\rm Myr}=\frac{360\times3600}{|f_{\rm arcsec/yr}|\times10^6}.
\]

Consequently:
- \(|f|=0.017\) arcsec/year implies \(T\approx76.235\) Myr.
- \(T=66\) Myr implies \(|f|\approx0.019636\) arcsec/year.

The SBDynT paper describes a roughly 66 Myr secular timescale, while our earlier catalogue comparison used \(-0.017\) arcsec/year as a working reference. These are not numerically identical. The reference frequency and its epoch/definition must be reconciled against the primary paper and the planetary secular-mode extraction before final detuning thresholds or integration durations are frozen.

**Action:** retain both values as separate documented inputs until resolved; do not silently replace one with the other. The existing frequency-concentration results relative to −0.017 arcsec/year remain descriptive of that chosen working reference only.

## 3. Data and compute gate

The paper reports a synthetic grid of 500,000 particles. The SBDynT methods paper states that the grid was integrated for 150 Myr, with outputs every 50,000 years; the full REBOUND simulation outputs totalled about 42 GB and required about 5,000 CPU-hours across 81 processors.

The accessible public catalogue is a table of osculating and proper elements, not the underlying time-resolved Simulationarchive. The compressed catalogue archive is approximately 88.6 MB; the GitHub connector's response-size ceiling prevented transfer of the complete archive into this execution environment. No real particle manifest or REBOUND archive could therefore be built or read during this run.

This is a hard data gate, not a negative scientific result.

## 4. What is and is not established

### Established
- The angle formula is implemented in a separately testable pure-math module.
- Four analytic unit tests pass.
- The period/frequency inconsistency has been identified and documented.
- The archive extraction utility remains prepared for a real SBDynT Simulationarchive.

### Not established
- No synthetic-grid particle IDs have been selected in this run.
- No initial-condition manifest has been generated.
- No REBOUND integration has been executed.
- No real archive has been read back.
- No particle has been classified as librating or circulating.
- No resonant capture, survival mechanism, or physical explanation has been demonstrated.

## 5. Exact next input needed

Provide either:
1. the catalogue file `ctno_grid_pe.csv` (or its compressed archive), so a reproducible particle manifest can be built; or
2. a compatible REBOUND Simulationarchive containing the candidate particles and Neptune, if one already exists.

For a new integration, the exact initial conditions and planetary state must be recoverable. The first run should be a small pilot before scaling to the 90–150 particle matched sample.

## 6. Updated stage gates

| Gate | Status |
|---|---|
| Catalogue frequency pattern | PASSED (descriptive) |
| Source and angle availability audit | PASSED |
| SBDynT archive API inspection | PASSED |
| Extraction utility authored | PASSED |
| Pure angle math unit tests | PASSED — 4/4 analytic tests |
| Frequency/period reference reconciliation | OPEN |
| Exact particle manifest | BLOCKED — catalogue bytes unavailable in runtime |
| Real REBOUND integration and archive readback | NOT STARTED |
| Critical-angle libration/circulation analysis | NOT STARTED |
| Robustness tests | NOT STARTED |

## 7. Sources

- Spencer et al., *On the Secular Evolution of Inclinations among the Classical Belt Trans-Neptunian Objects*, DOI: 10.3847/1538-3881/aeca19.
- Spencer et al., *Small Body Dynamics with SBDynT: Proper Elements and Chaos Analysis*, DOI: 10.3847/1538-3881/ae581c.
- SBDynT source: https://github.com/small-body-dynamics/SBDynT
- Synthetic catalogue: Zenodo DOI 10.5281/zenodo.22285391.
