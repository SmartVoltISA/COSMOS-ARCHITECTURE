# Ω-SOLAR — 2026-12-28 continuation log

## Work completed

1. Confirmed from the published paper's data-availability statement that the public synthetic catalogue is a table of osculating and proper elements, not a full orbital-angle time series.
2. Inspected the public SBDynT source:
   - `src/sbdynt/tools.py`: `read_sa_by_hash` reads a REBOUND Simulationarchive and returns time series of a, e, inclination, node, argument of perihelion, mean anomaly and time for a particle hash.
   - `src/sbdynt/resonances.py`: `read_sa_for_resonance` reads orbital-angle histories from archives and constructs mean-motion resonant angles. Its MMR angle must not be confused with the secular angle being tested here.
   - `src/sbdynt/prop_elem.py`: proper-element objects can retain time arrays when requested.
3. Added `ANALYSIS/OMEGA-SOLAR/extract_secular_angle.py`, which reads one test particle and Neptune from an archive and computes the candidate osculating secular angle in both barycentric and heliocentric coordinates.
4. The extraction utility was written to fail closed if the particle and Neptune time arrays do not align. It labels bounded motion over a finite interval as a candidate only, never as confirmed libration.

## Correct angle definition

For the candidate frequency combination:

\[
g+s-g_8-s_8\approx0,
\]

the corresponding relative angle is:

\[
\theta(t)=
[\varpi(t)-\varpi_8(t)]
+
[\Omega(t)-\Omega_8(t)],
\qquad \varpi=\Omega+\omega.
\]

Thus:

\[
\dot\theta\approx g+s-g_8-s_8.
\]

Earlier shorthand `varpi + Omega` omitted the planetary reference phase. The integration protocol now uses the full relative angle. The osculating Neptune angles are only a first proxy for the relevant planetary secular eigenmode; filtered planetary phases should be compared before a final physical interpretation.

## What has NOT been done

- No new REBOUND integration has been run in this stage.
- No Simulationarchive with the selected synthetic particles has yet been obtained or generated.
- No libration/circulation labels have been assigned to actual particles.
- No claim of resonant capture or a new physical mechanism is made.

## Current stage gates

| Gate | Status |
|---|---|
| Catalogue frequency pattern | PASSED |
| Source availability boundary | PASSED |
| SBDynT archive-reading API inspection | PASSED |
| Secular-angle extraction utility authored and committed | PASSED — code not yet run against a real archive |
| Exact particle selection and initial-condition manifest | NOT STARTED |
| Test integration and archive readback | NOT STARTED |
| Libration/circulation analysis | NOT STARTED |
| Longer-duration and coordinate/integrator robustness | NOT STARTED |

## Immediate next action

Build a reproducible particle manifest for the peak and control groups, including exact source-row identifiers, initial osculating elements, proper elements, quality flags, stratum, and random seed. Then run a small pilot integration, save its REBOUND Simulationarchive and checksum, and validate the extraction script against that archive before scaling the sample.

## Sources

- Spencer et al. 2026, *On the Secular Evolution of Inclinations among the Classical Belt Trans-Neptunian Objects*, DOI 10.3847/1538-3881/aeca19.
- SBDynT source: https://github.com/small-body-dynamics/SBDynT
- SBDynT paper: Spencer et al. 2026, *Small Body Dynamics with SBDynT: Proper Elements and Chaos Analysis*, DOI 10.3847/1538-3881/ae581c.


## Continuation — supplied catalogue processed (2026-12-28)

- Received and validated `ctno_grid_pe.csv`: 497,950 rows, 21 columns; SHA-256 `29c10a417f1d9d57ef438f27495cc679f59d353cae972c50f81d4f778e133efd`.
- Reproduced the filtering pipeline: 41,614 eligible rows after quality, physical, region, and resonance-gap filters.
- Built a seeded, stratified 144-particle manifest: 48 peak, 48 lower-control, 48 upper-control; 8 particles in each of 18 populated (a,e,inclination-group) strata; seed 20261228.
- Re-ran the committed manifest builder against the supplied ZIP. The generated manifest and ID list matched the exported files byte-for-byte.
- The catalogue does not contain mean anomaly, a reference epoch, or the planetary initial state. Thus the manifest is a reproducible catalogue selection, but it is not an integration-ready set of six-dimensional initial conditions. No REBOUND integration has been run.
- The 144-particle sample's median g+s values are −0.01865 (peak), −0.01432 (lower control), and −0.02063 (upper control) arcsec/year. These are descriptive frequency summaries only.
- Timescale audit: the TNO evolution paper describes a ~66 Myr long-period evolution; the SBDynT methods paper gives a table value of 0.017 arcsec/year for ±g8+s8, corresponding arithmetically to ~74.99 Myr, and separately describes the combined Neptune rate as ~70 Myr. Preserve these as distinct published approximations pending direct extraction of the planetary mode phase.
- Updated stage gates: reproducible particle selection PASSED; exact initial conditions BLOCKED; integration and angle-history analysis NOT STARTED.
- Full details: `RESULTS/OMEGA-SOLAR/2026-12-28_144-PARTICLE-MANIFEST-AND-DATA-GATE.md`.
