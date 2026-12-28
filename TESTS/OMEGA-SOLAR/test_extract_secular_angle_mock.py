"""Mock-based tests for extract_secular_angle.py.

These tests validate the local extraction logic without claiming to validate
REBOUND/SBDynT archive I/O or real Solar-System dynamics.
"""
import importlib.util
import sys
import types
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "ANALYSIS" / "OMEGA-SOLAR" / "extract_secular_angle.py"

# Isolate the utility from the external SBDynT dependency; only its documented
# read_sa_by_hash return contract is mocked here.
fake_sbdynt = types.ModuleType("sbdynt")
fake_sbdynt.tools = types.SimpleNamespace(read_sa_by_hash=None)
sys.modules["sbdynt"] = fake_sbdynt

spec = importlib.util.spec_from_file_location("omega_secular_extractor", SCRIPT)
extractor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(extractor)


def reader_for(theta, times=None, neptune_node=None):
    theta = np.asarray(theta, dtype=float)
    if times is None:
        times = np.arange(len(theta), dtype=float) * 5000.0
    times = np.asarray(times, dtype=float)
    if neptune_node is None:
        neptune_node = np.zeros(len(theta))
    neptune_node = np.asarray(neptune_node, dtype=float)

    def read_sa_by_hash(obj_hash, archivefile, center):
        if obj_hash == "neptune":
            return (
                1, np.full(len(times), 30.0), np.zeros(len(times)),
                np.zeros(len(times)), neptune_node, np.zeros(len(times)),
                np.zeros(len(times)), times,
            )
        # Neptune's angles are zero; TP node=0 and arg_peri=theta.
        return (
            1, np.full(len(times), 43.0), np.full(len(times), 0.05),
            np.full(len(times), 0.1), np.zeros(len(times)), theta,
            np.zeros(len(times)), times,
        )
    return read_sa_by_hash


def test_bounded_angle_writes_csv_and_summary(tmp_path):
    phase = np.linspace(0, 4 * np.pi, 101)
    fake_sbdynt.tools.read_sa_by_hash = reader_for(2.0 + 0.35 * np.sin(phase))
    result = extractor.analyze(Path("mock.bin"), "candidate-1", "bary", tmp_path)

    assert result["finite_interval_diagnostic"] == "bounded_over_interval_not_proof"
    assert result["snapshots"] == 101
    assert result["duration_year"] == 500_000.0
    assert Path(result["csv_output"]).is_file()
    assert (tmp_path / "candidate-1_bary_secular_angle_summary.json").is_file()


def test_full_revolutions_are_reported_as_observed_circulation(tmp_path):
    theta = np.linspace(0, 4 * np.pi, 101)
    fake_sbdynt.tools.read_sa_by_hash = reader_for(theta)
    result = extractor.analyze(Path("mock.bin"), "control-1", "helio", tmp_path)

    assert result["finite_interval_diagnostic"] == "circulation_observed"
    assert result["unwrapped_span_deg"] > 700.0


def test_particle_neptune_time_mismatch_fails_closed(tmp_path):
    theta = np.linspace(0, 1, 10)
    particle_times = np.arange(10, dtype=float)
    neptune_times = particle_times + 1.0

    def read_sa_by_hash(obj_hash, archivefile, center):
        t = neptune_times if obj_hash == "neptune" else particle_times
        return (1, np.ones(10), np.zeros(10), np.zeros(10),
                np.zeros(10), theta, np.zeros(10), t)

    fake_sbdynt.tools.read_sa_by_hash = read_sa_by_hash
    try:
        extractor.analyze(Path("mock.bin"), "candidate-2", "bary", tmp_path)
    except RuntimeError as exc:
        assert "time arrays do not align" in str(exc)
    else:
        raise AssertionError("misaligned time arrays were not rejected")


def test_missing_hash_fails_closed():
    fake_sbdynt.tools.read_sa_by_hash = lambda **kwargs: (
        0, None, None, None, None, None, None, None
    )
    try:
        extractor.read_orbit(Path("mock.bin"), "missing", "bary")
    except RuntimeError as exc:
        assert "Could not read hash" in str(exc)
    else:
        raise AssertionError("failed particle lookup was not rejected")
