# Ω-SOLAR / TNO — Synthetic-grid secular-frequency analysis

**Record date:** 2026-12-28  
**Status:** TESTED — statistical frequency pattern reproduced; physical resonance/libration remains UNRESOLVED.  
**Project:** COSMOS-ARCHITECTURE  
**Research question:** Does the inclination dependence of the proper secular frequency sum \(F=g+s\), observed in the known TNO catalogue, also appear in the synthetic classical-belt particle grid?

## 1. Sources and provenance

- Spencer, Ragozzine, Volk & Malhotra, *On the Secular Evolution of Inclinations among the Classical Belt Trans-Neptunian Objects*, DOI: [10.3847/1538-3881/aeca19](https://doi.org/10.3847/1538-3881/aeca19).
- Synthetic and observed catalogues: Zenodo DOI [10.5281/zenodo.22285391](https://doi.org/10.5281/zenodo.22285391).
- GitHub source repository: [dallinspencer/TNO-Secular-Dynamics-Catalog](https://github.com/dallinspencer/TNO-Secular-Dynamics-Catalog).
- Synthetic source file: `ctno_grid_pe.csv`, 497,950 rows, 21 columns, 196,379,172 bytes.
- SHA-256 of analyzed CSV: `29c10a417f1d9d57ef438f27495cc679f59d353cae972c50f81d4f778e133efd`.
- The published work describes 400,000 full classical-belt particles plus two denser cold-classical subsets, giving approximately 500,000 synthetic particles. The CSV contains 497,950 rows.

## 2. Coordinate convention and units

The synthetic initial inclinations and orbital angles are defined relative to the **invariable plane** (the total angular-momentum plane) of the initialized planetary system, not the terrestrial equator and not the Earth-orbit plane. The proper inclination used here is reconstructed as:

\[
I_{free}=\arcsin(\mathrm{PropSinI}).
\]

The catalogue's secular frequencies \(g\) and \(s\) are treated in arcseconds per year, consistent with the paper's planetary secular-frequency discussion. We define:

\[
F=g+s, \qquad \delta=F-(g_8+s_8).
\]

For the numerical proximity test we use the working reference \(g_8+s_8\approx-0.017\;\mathrm{arcsec/yr}\), so \(|F+0.017|\) is the absolute detuning. This is a frequency-proximity indicator, not proof of resonance capture.

## 3. Filters and sample construction

All rows were first checked for finite numeric values. The physical-validity screen required:
- `PropSMA > 0`;
- `0 ≤ PropEcc < 1`;
- `0 ≤ PropSinI ≤ 1`.

The nominal quality screen required:
- `PropSMA_err < 0.1 au`;
- `PropEcc_err < 0.05`;
- `PropSinI_err < 0.02`;
- `g_err < 0.1 arcsec/yr`;
- `s_err < 0.1 arcsec/yr`.

The target proper-element region was:
- \(42.3\leq a_{free}\leq44.5\) au;
- \(0\leq e_{free}\leq0.1\);
- \(0^\circ\leq I_{free}\leq10^\circ\).

To follow the catalogue notebook's resonance-gap convention, objects within 0.05 au of the listed centers 43.67, 42.275, 44.5, 47.78 and 41.05 au were excluded.

| Stage | Rows |
|---|---:|
| Input CSV | 497,950 |
| Finite + physically valid proper elements | 287,973 |
| Plus nominal quality limits | 261,226 |
| Plus target proper-element region | 44,828 |
| Plus exclusion of listed resonance bands | **41,614** |

**Correction to an earlier conversational estimate:** the nominal quality-filter count is 261,226, not 260,759. The final analysis sample of 41,614 is unchanged from the recomputation.

## 4. Main result

For the 41,614 selected synthetic particles:

- Spearman \(\rho(I_{free},g+s)=-0.857241\).
- Partial rank correlation controlling for proper semimajor axis and proper eccentricity: \(\rho_{partial}=-0.869235\). This was calculated by ranking each variable, regressing the inclination and frequency ranks separately on an intercept plus the ranks of \(a_{free}\) and \(e_{free}\), then correlating the residuals.

The strong negative relation remains across the two broad semimajor-axis regions and across the tested eccentricity ranges:

| Subsample | N | Spearman rho |
|---|---:|---:|
| 42.3–43.7 au | 23,888 | −0.818 |
| 43.7–44.5 au | 17,726 | −0.924 |
| e = 0–0.03 | 11,344 | −0.936 |
| e = 0.03–0.06 | 15,113 | −0.916 |
| e = 0.06–0.10 | 15,157 | −0.766 |

### Frequency distribution by proper inclination

| \(I_{free}\) | N | Median \(g+s\) (arcsec/yr) | Within ±0.005 of −0.017 | Share |
|---|---:|---:|---:|---:|
| 0–2° | 8,022 | +0.00256 | 216 | 2.7% |
| 2–4° | 9,319 | −0.00144 | 272 | 2.9% |
| 4–5° | 3,383 | −0.00835 | 542 | 16.0% |
| 5–6° | 2,125 | −0.01289 | 1,198 | 56.4% |
| 6–7° | 5,252 | −0.01888 | 3,473 | 66.1% |
| 7–8° | 4,705 | −0.02795 | 827 | 17.6% |
| 8–9° | 4,838 | −0.03592 | 354 | 7.3% |
| 9–10° | 3,970 | −0.04352 | 181 | 4.6% |

In the 6–7° band, 4,543/5,252 particles (86.5%) lie within ±0.01 arcsec/yr of the working reference frequency.

### Dependence on semimajor axis in the 6–7° band

| Proper semimajor axis | N | Median \(g+s\) | Share within ±0.005 |
|---|---:|---:|---:|
| 42.3–43.0 au | 1,198 | −0.02000 | 48.2% |
| 43.0–43.7 au | 1,617 | −0.01883 | 62.8% |
| 43.7–44.5 au | 2,437 | −0.01881 | 77.1% |

This indicates that the frequency concentration near the working reference becomes stronger toward the 43.7–44.5 au kernel region within this selected inclination band. It is a descriptive result and requires independent checks against the full frequency map and the original integration outputs.

## 5. Filter sensitivity

The negative inclination-frequency correlation is robust to the tested quality thresholds:

| Quality thresholds \((a_{err},e_{err},\sin I_{err},g_{err},s_{err})\) | N | Spearman rho |
|---|---:|---:|
| (0.05, 0.02, 0.01, 0.05, 0.05) | 41,132 | −0.8642 |
| (0.10, 0.05, 0.02, 0.10, 0.10) | 41,614 | −0.8572 |
| (0.20, 0.10, 0.05, 0.20, 0.20) | 41,968 | −0.8524 |
| (0.50, 0.20, 0.10, 0.50, 0.50) | 42,392 | −0.8459 |
| (1.00, 1.00, 0.20, 1.00, 1.00) | 42,524 | −0.8448 |

## 6. Comparison with the observed catalogue

The previously validated observed-object sample contains 675 objects under the corresponding proper-element and quality selection:
- observed sample Spearman \(\rho=-0.52866\);
- observed partial rank correlation controlling for \(a_{free}\) and \(e_{free}\): \(-0.54936\).

The synthetic grid therefore exhibits a substantially stronger inclination-frequency relation than the observed catalogue. The median \(g+s\) values in the higher-inclination bins are broadly similar between the two samples, but the real sample is much smaller and sparse above 4°.

This is a cross-sample statistical comparison, not a one-to-one validation of the transfer function.

## 7. Interpretation and limits

### Supported by this calculation
1. The synthetic proper-element grid contains a strong negative relation between proper inclination and \(g+s\) in the selected 42.3–44.5 au, \(e\leq0.1\), \(I\leq10^\circ\) region.
2. The relation persists after rank-based control for proper semimajor axis and eccentricity.
3. A large fraction of the 5–7° synthetic sample lies close in frequency to the working \(g_8+s_8\) reference, with the strongest concentration in 6–7°.
4. The relation is not an artefact of the observed catalogue alone; it is also present in the synthetic grid.

### Not established
1. Frequency proximity alone does not demonstrate resonant libration or capture.
2. The CSV does not provide the time series of \(\Delta\phi=\Delta\Omega+\Delta\varpi\) needed to test libration directly.
3. The CSV does not contain a verified final-osculating-element survival flag. The published survival fraction is defined from final orbital elements after integration; it must not be reconstructed from invalid proper elements or guessed from this CSV.
4. The selected synthetic sample is a proper-element-space slice designed for comparison with the observed proper-element sample. It is not an exact reproduction of every selection step in the authors' transfer-function notebook, which initially selects synthetic particles in osculating-element space.
5. The frequency-concentration fractions depend on the working reference value and tolerance. They should be rechecked against the exact planetary frequencies and the authors' full-resolution maps.
6. The analysis does not identify a new planet or a new dynamical mechanism.

### Notebook implementation note
The public `Transfer Function Demo.ipynb` computes `combined = weights * stab_weights`, normalizes it, but returns `weights` rather than `combined`. Therefore the demo function as written does not apply its calculated stability weights to the returned transfer weights. This is an implementation inconsistency in the demonstration notebook; it does not by itself invalidate the paper's published analysis.

## 8. Next experiments

1. Produce full 2D/3D frequency maps in \((a_{free},e_{free},I_{free})\), including the detuning \(\delta=(g+s)-(g_8+s_8)\).
2. Compare the frequency map with the paper's published instability and survival maps, without treating unknown CSV values as survival labels.
3. Recover the original integration outputs or angle histories and test whether \(\Delta\phi=\Delta\Omega+\Delta\varpi\) librates or circulates.
4. Recompute the observed/synthetic comparison under identical quality and resonance-gap rules.
5. Preserve the invariable-plane reference convention throughout this reproduction. Do not modify the Ω conceptual model based on this standard-coordinate analysis.

## 9. Reproducibility

Run:

```bash
python ANALYSIS/OMEGA-SOLAR/analyze_ctno_grid.py /path/to/ctno_grid_pe.csv --outdir results
```

Dependencies: `pandas`, `numpy`, `scipy`.

The script writes:
- `inclination_frequency_summary.csv`;
- `a_i_frequency_map.csv`;
- `broad_a_inclination_summary.csv`;
- `analysis_metadata.json`.

**Research status:** statistical frequency structure = TESTED / SUPPORTED in this dataset; resonant libration and causal instability mechanism = UNRESOLVED pending angle histories and independent map comparison.
