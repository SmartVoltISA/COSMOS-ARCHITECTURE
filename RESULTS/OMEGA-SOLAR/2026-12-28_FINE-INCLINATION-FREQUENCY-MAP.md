# Ω-SOLAR — Fine inclination and frequency-map follow-up

**Date:** 2026-12-28  
**Parent analysis:** `RESULTS/OMEGA-SOLAR/2026-12-28_SYNTHETIC-GRID-RESONANCE-ANALYSIS.md`  
**Status:** TESTED — descriptive frequency-map structure; resonant libration still UNRESOLVED.

## 1. Purpose

Follow up the broad inclination bins by using 0.25° bins and checking whether the proximity of the synthetic proper frequency sum \(F=g+s\) to the working planetary reference \(g_8+s_8=-0.017\;\mathrm{arcsec/yr}\) is localized in inclination, and whether it persists across semimajor-axis regions.

This is a map of **frequency proximity**, not a map of proven resonant capture.

## 2. Fine inclination scan

Selection is identical to the parent report: 41,614 synthetic particles, proper-element region 42.3–44.5 au, e ≤ 0.1, I ≤ 10°, nominal quality limits, and the stated resonance-gap exclusions.

| Proper inclination bin | N | Median g+s | Fraction within ±0.005 |
|---|---:|---:|---:|
| 4.125–4.375° | 987 | −0.007 | 9.2% |
| 4.375–4.625° | 922 | −0.008 | 12.4% |
| 4.625–4.875° | 810 | −0.009 | 19.9% |
| 4.875–5.125° | 664 | −0.010 | 26.5% |
| 5.125–5.375° | 554 | −0.011 | 35.9% |
| 5.375–5.625° | 460 | −0.012 | 47.6% |
| 5.625–5.875° | 441 | −0.013 | 56.5% |
| 5.875–6.125° | 670 | −0.017 | 79.3% |
| 6.125–6.375° | 1,274 | −0.018 | **90.0%** |
| 6.375–6.625° | 1,468 | −0.019 | 74.8% |
| 6.625–6.875° | 1,288 | −0.019 | 55.7% |
| 6.875–7.125° | 1,222 | −0.022 | 41.9% |
| 7.125–7.375° | 1,170 | −0.025 | 26.9% |
| 7.375–7.625° | 1,140 | −0.027 | 19.4% |

The strongest local frequency concentration occurs in the 6.125–6.375° bin: 1,146 of 1,274 particles (about 90.0%) lie within ±0.005 arcsec/yr of the reference value. The neighboring 5.875–6.125° bin also shows a strong concentration.

## 3. Cross-check across semimajor axis

For the 6.0–6.25° inclination interval:

| Proper semimajor axis | N | Median g+s | Fraction within ±0.005 |
|---|---:|---:|---:|
| 42.3–43.0 au | 316 | −0.01871 | 86.4% |
| 43.0–43.7 au | 320 | −0.01756 | 85.6% |
| 43.7–44.5 au | 638 | −0.01850 | 93.9% |

The concentration is present in all three semimajor-axis bands and is strongest in the 43.7–44.5 au kernel band. This argues against the narrow peak being confined to only one of these broad semimajor-axis regions.

## 4. Eccentricity cross-check

In the broader 6–7° interval, the median \(g+s\) remains between −0.0202 and −0.0183 arcsec/yr across five eccentricity slices from e = 0–0.02 through 0.08–0.10. This is a descriptive robustness check; the detailed fraction within the frequency tolerance varies by eccentricity slice.

## 5. Relation to the published instability

The paper describes an inclination-dependent instability around the 4–6° proper-inclination boundary and associates it with the \(g+s-g_8-s_8\approx0\) secular resonance. The present frequency map places its strongest narrow-bin concentration just above 6°, near 6.1–6.4°. This is not yet a contradiction: the published instability, the location of the frequency contour, the proper-element bins, and the surviving-particle selection are different quantities. They must be compared on the same \((a,e,I)\) grid before interpreting any offset.

## 6. Next decisive tests

1. Build a full \((a,e,I)\) detuning map using \(\delta=(g+s)-(g_8+s_8)\), with counts per cell and uncertainty diagnostics.
2. Compare that map with the paper's published frequency contours and its separately defined survival fractions.
3. Obtain time histories of \(\Delta\phi=\Delta\Omega+\Delta\varpi\) for representative particles in the 5.5–6.5° concentration and matched control particles outside it. Test libration versus circulation.
4. Do not infer survival or resonance capture from frequency proximity alone.

**Current conclusion:** the synthetic grid contains a narrow, reproducible concentration of \(g+s\) near the planetary reference around \(I_{free}\approx6.1–6.4^\circ\), across the three broad semimajor-axis bands tested. This is a candidate region for direct resonant-angle investigation, not yet proof of libration or a new dynamical mechanism.
