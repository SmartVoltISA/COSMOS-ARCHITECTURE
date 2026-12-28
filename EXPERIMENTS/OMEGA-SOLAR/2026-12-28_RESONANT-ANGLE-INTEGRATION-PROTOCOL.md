# Ω-SOLAR — Stage gate and resonant-angle integration protocol

**Date:** 2026-12-28  
**Status:** PROTOCOL DESIGNED — not yet executed.  
**Parent records:**
- `RESULTS/OMEGA-SOLAR/2026-12-28_SYNTHETIC-GRID-RESONANCE-ANALYSIS.md`
- `RESULTS/OMEGA-SOLAR/2026-12-28_FINE-INCLINATION-FREQUENCY-MAP.md`

## 1. Evidence boundary

The public `ctno_grid_pe.csv` contains osculating and proper elements for the synthetic particles. It is a catalogue of computed elements, not a time-series archive. The paper's data-availability statement identifies the synthetic grid as the data used for transfer-function and stability-map work; it does not claim to include the complete orbital-angle histories.

Therefore:
- Frequency proximity can be tested from the catalogue.
- Resonant libration cannot be proven from the catalogue alone.
- The survival map must not be treated as angle history or inferred from proper-element density.
- A direct libration test requires the underlying REBOUND Simulationarchive or a new numerical integration.

Source: Spencer et al. 2026, DOI 10.3847/1538-3881/aeca19; Zenodo DOI 10.5281/zenodo.22285391.

## 2. Correct critical angle

The candidate secular combination is:

\[
g+s-g_8-s_8\approx0.
\]

Its associated critical angle must have the matching time derivative. For prograde orbital elements, define:

\[
\theta(t)=
[\varpi(t)-\varpi_8(t)]
+
[\Omega(t)-\Omega_8(t)],
\]

where \(\varpi=\Omega+\omega\), and subscript 8 denotes Neptune's orbital angles / the relevant Neptune-associated secular mode approximation.

Equivalently:

\[
\theta(t)=\varpi+\Omega-\varpi_8-\Omega_8.
\]

Then:

\[
\dot\theta\simeq g+s-g_8-s_8.
\]

**Important correction to shorthand in earlier notes:** writing only \(\varpi+\Omega\) omits the planetary reference angles. The full relative critical angle is required for a physical libration test. The planetary eigenmode is not exactly identical to instantaneous Neptune's osculating angle at all times; the implementation must state whether it uses Neptune's osculating angles or a filtered secular-mode phase, and should compare both where possible.

The angle must be wrapped to \([0,360^\circ)\) for plotting, while unwrapped values may be retained for numerical frequency and circulation checks.

## 3. What the open-source tool supports

SBDynT is an open-source Python tool built on REBOUND. Its public source documents:
- long integrations of small bodies and clones;
- Simulationarchive output;
- reading orbital elements from archives;
- output arrays for osculating and filtered elements;
- resonance-analysis routines that recover orbital angles and resonant-angle time series.

Relevant source:
- https://github.com/small-body-dynamics/SBDynT
- `src/sbdynt/prop_elem.py`
- `src/sbdynt/resonances.py`
- `docs/notebooks/Advanced-Features-and-Tools/proper_elements_advanced.ipynb`

The `read_sa_for_resonance` routine is designed for mean-motion resonances, but it reads the time histories of semimajor axis, eccentricity, inclination, node, perihelion argument and mean anomaly from a Simulationarchive. A custom secular critical angle can be calculated from those histories and the planetary histories. Do not mistake the MMR angle returned by that routine for the secular angle defined above.

## 4. Preregistered sample design

The first integration batch should be a small, auditable sample, not a 500,000-particle brute-force run.

Select particles from the synthetic grid with:
- nominal quality filters as in the parent report;
- proper semimajor axis 42.3–44.5 au;
- proper eccentricity 0–0.1;
- proper inclination 5.5–6.75° for the candidate group;
- no particle within the same 0.05 au resonance-gap masks used in the catalogue analysis.

Candidate groups:
1. Peak group: 6.125–6.375°.
2. Lower control: 5.5–5.875°.
3. Upper control: 6.625–6.875°.

Within each group, stratify across the three semimajor-axis bands 42.3–43.0, 43.0–43.7 and 43.7–44.5 au and across eccentricity. Select at least 10 particles per populated stratum where computational resources permit. Record exact particle IDs and initial conditions before integration. Avoid selecting only the particles closest in frequency to the target; retain random controls within each stratum.

A first diagnostic batch of 90–150 particles is suitable for feasibility and pipeline validation. It is not sufficient by itself for a population-level estimate of the libration fraction.

## 5. Integration and output plan

Use the SBDynT / REBOUND framework and preserve:
- exact initial conditions and coordinate frame;
- planetary initial state and epoch;
- integrator and timestep settings;
- integration duration and output cadence;
- Simulationarchive file and checksum;
- software version / commit;
- particle identifier mapping.

A 150 Myr run is the initial benchmark because SBDynT's TNO proper-element workflow uses this order of integration duration and 5 kyr output cadence by default. However, the candidate forcing period is around 66 Myr, so 150 Myr spans only a little over two such cycles. Any borderline or apparently intermittent librator must be extended, ideally to at least 300 Myr, before classification.

The actual cadence and integrator must be tested for numerical convergence. Repeat a subset with a finer output cadence and/or independent integrator settings. If the critical angle is sampled too coarsely, apparent circulation or libration may be misclassified.

## 6. Libration classification — preregistered

For each particle:
1. Compute \(\theta(t)\) from the particle and Neptune angles, with a documented choice of osculating or filtered planetary phase.
2. Unwrap the angle and retain the wrapped version for visualization.
3. Check whether the wrapped angle remains bounded around a center and avoids full circulation over the analyzed interval.
4. Estimate the libration center, amplitude, period, and fraction of the time series spent in bounded libration.
5. Detect transitions between libration and circulation; do not force a single label if the trajectory switches.
6. Compare the peak group against matched lower and upper controls.
7. Test sensitivity to integration duration, output cadence, and the planetary phase definition.

A frequency match without bounded-angle behavior is classified as **near-commensurate / circulation**, not resonant capture.

## 7. Negative controls and falsifiers

Negative controls:
- matched particles with \(|(g+s)-(g_8+s_8)|\) clearly outside the candidate tolerance;
- particles from the lower and upper inclination control bands;
- shuffled particle-to-frequency labels as a statistical pipeline check.

The candidate libration interpretation is weakened or rejected if:
- peak-group angles circulate through the full 360° range;
- the bounded-angle fraction is not higher than matched controls;
- the result disappears with longer integrations;
- the result depends strongly on output cadence or angle convention;
- a different planetary phase definition removes the apparent bounded behavior.

## 8. Stage gates

| Gate | Required evidence | Status |
|---|---|---|
| A — Catalogue frequency pattern | Reproducible frequency concentration in synthetic proper elements | PASSED |
| B — Source and angle availability | Confirmed public catalogue lacks full angle histories; SBDynT supports archive-based orbital histories | PASSED |
| C — Reproducible particle selection | Exact IDs, strata, random seed and initial conditions archived | NOT STARTED |
| D — Integration pipeline | Test-particle integration and archive readback verified | NOT STARTED |
| E — Critical-angle test | Libration/circulation classified for candidates and controls | NOT STARTED |
| F — Robustness | Longer runs, cadence/integrator checks, planetary phase alternatives | NOT STARTED |

## 9. Current conclusion

The synthetic grid has a strong concentration of \(g+s\) near the working \(g_8+s_8\) reference around \(I_{free}\approx6.1–6.4^\circ\). This identifies a candidate phase-space region for direct dynamical investigation.

**No libration, resonance capture, survival mechanism, new planet, or new physical law has yet been demonstrated.** The next decisive result must come from time-resolved orbital-angle histories and matched control integrations.
