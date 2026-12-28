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
