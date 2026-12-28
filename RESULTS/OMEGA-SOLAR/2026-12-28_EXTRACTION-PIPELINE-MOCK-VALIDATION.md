# Ω-SOLAR — extraction pipeline mock validation

**Date:** 2026-12-28  
**Scope:** Unit-level validation of the custom secular-angle extraction logic.  
**Status:** MOCK TESTS PASSED; REAL ARCHIVE VALIDATION NOT PERFORMED.

## Test execution

The extraction utility was exercised with a mocked implementation of the documented SBDynT `read_sa_by_hash` return contract. Four tests passed:

1. A bounded synthetic angle is exported to CSV and JSON and receives the deliberately cautious label `bounded_over_interval_not_proof`.
2. A synthetic angle completing multiple full turns is labelled `circulation_observed`.
3. Particle/Neptune time-array mismatch is rejected rather than silently interpolated.
4. A failed particle-hash lookup is rejected.

Command: `pytest -q`  
Result: **4 passed**.

## API contract cross-check

The public SBDynT source documents the archive reader's output as:
- success flag (1 on success, 0 on failure);
- semimajor axis in au;
- eccentricity;
- inclination, node, argument of perihelion and mean anomaly in radians;
- simulation time in years.

This is consistent with the extraction utility's units and its `flag == 1` success check. Source: https://github.com/small-body-dynamics/SBDynT/blob/49f917c54b46af89112d3e288c8721f528f7ea9c/src/sbdynt/tools.py

## Evidence boundary

These tests validate the utility's own array handling, angle calculation, output writing and fail-closed checks under controlled mock input. They do **not** validate:
- actual REBOUND Simulationarchive reading;
- SBDynT installation or runtime compatibility;
- actual particle hashes or archive contents;
- the physical critical angle's libration;
- the use of filtered Neptune secular eigenmode phases.

No real-particle dynamical result follows from this test run. The next gate remains acquisition or generation of a real archive and validation on a pilot particle plus Neptune.

## Stage-gate update

| Gate | Status |
|---|---|
| Catalogue frequency pattern | PASSED |
| Source and archive-reader contract inspection | PASSED |
| Extraction utility authored | PASSED |
| Mock tests for extraction logic | PASSED — 4/4 |
| Real Simulationarchive readback | NOT STARTED |
| Exact sample manifest | NOT STARTED |
| Pilot integration | NOT STARTED |
| Critical-angle libration/circulation test | NOT STARTED |
| Robustness runs | NOT STARTED |

## Conclusion

The analysis code has passed a small mock-based software check. The scientific experiment itself has **not** yet been run. The principal blocker is still the absence of a real REBOUND archive for the selected particles and a reproducible manifest of their initial conditions.
