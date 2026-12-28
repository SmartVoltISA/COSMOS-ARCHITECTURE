# Ω-SOLAR — Critical audit before claiming a 6.1–6.4° resonance band

**Date:** 2026-12-28  
**Status:** REVIEW REQUIRED — previous fine-bin result remains exploratory, not a confirmed physical resonance.

## 1. Why this audit is necessary

The preceding analysis identified a narrow concentration of the synthetic frequency sum \(F=g+s\) near the working reference \(-0.017\;\mathrm{arcsec/yr}\), most prominent around \(I_{free}\approx6.1–6.4^\circ\).

Before interpreting this as a localized dynamical feature, we must test the construction of the synthetic sample. The source notebook explicitly states that the CSV combines three synthetic particle populations with different initial sampling densities:

| Population | Row indices in source notebook | Approximate count | Initial domain |
|---|---:|---:|---|
| Full Classical belt | 0–398,099 | 398,100 | a 40–48 au, e 0–0.3, I 0–40° |
| Cold Classical belt | 398,100–447,899 | 49,800 | a 42–47.5 au, e 0–0.15, I 0–10° |
| Cold inner-main + Kernel | 447,900–497,949 | 50,050 | a 42–45 au, e 0–0.1, I 0–10° |

The source notebook warns that the combined grid is non-uniform outside carefully restricted regions and that the denser cold subsets increase local resolution. Therefore, a pooled correlation or a pooled narrow-bin fraction can be influenced by the intentional mixture of populations and their different sampling densities.

The pooled analysis is not invalid, but it is not sufficient to establish that the 6.1–6.4° concentration is a physical, population-independent feature. We must calculate the same statistics separately for all three source populations and compare them.

## 2. Reassessment of the previous fine-bin result

The reported 6.125–6.375° bin contained 1,274 particles, of which about 90% were within ±0.005 arcsec/yr of the approximate reference frequency.

This result is retained as an exploratory observation, with three qualifications:

1. The reference \(g_8+s_8=-0.017\) arcsec/yr is a working rounded value. Frequency proximity must be tested across a reasonable reference-frequency range and then against the exact value and convention used by the paper.
2. The synthetic catalogue is a mixture of three deliberately different sampling grids. The pooled bin fraction is not a natural population fraction.
3. A frequency histogram does not demonstrate libration. The proper critical angle must be followed through time.

Accordingly, the phrase **“candidate band for angle-history testing”** is appropriate. The phrase **“confirmed resonance band”** is not.

## 3. Public source evidence and physical interpretation

The 2026 paper reports an inclination-dependent instability in the classical belt over approximately 42–45 au associated with \(g+s-g_8-s_8\approx0\). Its abstract also states that the cold-classical inclination boundary is not set directly by this resonance and that the belt is generally little altered by resonance or instability since the end of planetary migration. This conclusion must remain part of our baseline comparison.

A related SBDynT paper notes that objects near nonlinear secular resonances can show long-period evolution on the order of 66 Myr, making the definition of filtered “proper” elements difficult for some objects. This is another reason not to treat a single catalogue frequency as a complete dynamical history.

## 4. Data-access audit

The public proper-element CSV contains static catalogue fields such as proper elements, filtered/oscillating elements, and frequency estimates. It does not contain a time series of \(\Omega(t)\), \(\varpi(t)\), or the critical resonant angle. It also does not provide the full initial mean anomalies and complete planetary state vectors needed to independently restart the original integrations from this CSV alone.

The source notebook documents the three grid populations and uses initial osculating elements carried along with the synthetic particles. The large source ZIP is 88.6 MB; the GitHub connector rejected a base64 retrieval because the decoded response exceeded its 64 MiB limit. A direct raw-file retrieval was not available in this session. Therefore, no claim is made that the ZIP or original integration trajectories have been obtained.

## 5. Required next computation

Run `ANALYSIS/OMEGA-SOLAR/audit_ctno_grid_strata.py` on the original `ctno_grid_pe.csv` file. The script:

- reproduces the nominal proper-element selection;
- labels rows by the three source populations using the documented row ranges;
- computes sample counts, Spearman correlation and partial rank correlation controlling for \(a_{free}\) and \(e_{free}\), separately by population;
- calculates 0.25° inclination-bin frequency summaries separately by population;
- sweeps the reference frequency from −0.018 to −0.016 arcsec/yr and proximity tolerances 0.0025, 0.005 and 0.01 arcsec/yr;
- writes CSV outputs so the pooled result can be compared against each component rather than treated as a population estimate.

If the 6.1–6.4° concentration appears independently in the full-grid population and the two denser subsets, it becomes a stronger candidate for angle-history follow-up. If it appears only after pooling or is dominated by one oversampled subset, we must downgrade or reject the pooled interpretation.

## 6. Decision gate

**Gate A — sampling robustness:** same qualitative feature in independent source populations and stable under reference/tolerance sweeps.  
**Gate B — dynamical confirmation:** critical-angle time series show bounded libration over multiple cycles, with matched non-resonant controls.  
**Gate C — physical interpretation:** compare the resulting location and width with the paper's published instability/survival maps using the same coordinate definitions and selection rules.

Until Gate B is passed, no resonant capture claim is permitted. Until Gate C is passed, no new mechanism or anomaly claim is permitted.

**Current decision:** retain the 6.1–6.4° feature as an exploratory frequency concentration; prioritize source-population stratification before further physical interpretation.
