"""Reproducible toy tests for Ω-Light 01.

Requirements: Python 3.10+, NumPy.
Run: python MODELS/omega_light_01.py

This is a graph/linear-wave toy model, not an electromagnetic or cosmological model.
"""
import json
import numpy as np


def weighted_periodic_laplacian(n: int, rng: np.random.Generator) -> np.ndarray:
    """Connected periodic ring with positive, nonuniform edge weights."""
    weights = 0.5 + rng.random(n)
    lap = np.zeros((n, n), dtype=float)
    for i, weight in enumerate(weights):
        j = (i + 1) % n
        lap[i, i] += weight
        lap[j, j] += weight
        lap[i, j] -= weight
        lap[j, i] -= weight
    return lap


def uniform_periodic_laplacian(n: int) -> np.ndarray:
    lap = np.zeros((n, n), dtype=float)
    for i in range(n):
        j = (i + 1) % n
        lap[i, i] += 1.0
        lap[j, j] += 1.0
        lap[i, j] -= 1.0
        lap[j, i] -= 1.0
    return lap


def wave_energy(u: np.ndarray, v: np.ndarray, lap: np.ndarray) -> float:
    return float(0.5 * (v @ v) + 0.5 * (u @ (lap @ u)))


def main() -> None:
    rng = np.random.default_rng(20261223)
    n = 256

    # Test A: graph Laplacian zero mode under weight changes and relabeling.
    lap = weighted_periodic_laplacian(n, rng)
    eig = np.linalg.eigvalsh(lap)

    permutation = rng.permutation(n)
    eig_permuted = np.linalg.eigvalsh(lap[np.ix_(permutation, permutation)])

    lap_extra = lap.copy()
    for _ in range(80):
        i, j = rng.choice(n, 2, replace=False)
        weight = 0.05 + 0.25 * rng.random()
        lap_extra[i, i] += weight
        lap_extra[j, j] += weight
        lap_extra[i, j] -= weight
        lap_extra[j, i] -= weight
    eig_extra = np.linalg.eigvalsh(lap_extra)

    # Explicitly break the global-shift symmetry by pinning one node.
    lap_pinned = lap_extra.copy()
    lap_pinned[0, 0] += 0.02
    eig_pinned = np.linalg.eigvalsh(lap_pinned)

    # Test B: scalar wave equation on a regular 1-D periodic lattice.
    # Velocity-Verlet integration; this is not a Maxwell field.
    lap_1d = uniform_periodic_laplacian(n)
    x = np.arange(n)
    distance = np.minimum((x - 64) % n, (64 - x) % n)
    u = np.exp(-(distance**2) / (2.0 * 4.0**2))
    u -= u.mean()
    v = np.zeros(n)
    dt = 0.1
    energy_initial = wave_energy(u, v, lap_1d)
    acceleration = -(lap_1d @ u)

    for _ in range(2000):
        u_next = u + dt * v + 0.5 * dt * dt * acceleration
        acceleration_next = -(lap_1d @ u_next)
        v_next = v + 0.5 * dt * (acceleration + acceleration_next)
        u, v, acceleration = u_next, v_next, acceleration_next

    energy_final = wave_energy(u, v, lap_1d)

    # Exact lattice dispersion: omega(k) = 2 |sin(k/2)| for c=1.
    k = np.linspace(0.0, 0.5, 11)
    omega = 2.0 * np.sin(k / 2.0)
    low_k_slope = float(np.polyfit(k[1:5], omega[1:5], 1)[0])

    # Test C: three-state algebraic mass matrix. The zero eigenvalue is
    # intentionally present in the ansatz; perturbing it demonstrates
    # that it is not protected by this matrix alone.
    m = 0.7
    mass_matrix = np.array(
        [[0.0, 0.0, 0.0],
         [0.0, 0.0, m],
         [0.0, m, 0.0]],
        dtype=float,
    )
    mass_eigenvalues = np.linalg.eigvalsh(mass_matrix)
    perturbed = mass_matrix.copy()
    perturbed[0, 0] = 0.1
    perturbed_eigenvalues = np.linalg.eigvalsh(perturbed)

    result = {
        "seed": 20261223,
        "nodes": n,
        "weighted_ring_lambda_min": float(eig[0]),
        "permuted_lambda_min": float(eig_permuted[0]),
        "after_80_random_positive_edges_lambda_min": float(eig_extra[0]),
        "after_single_node_pin_kappa_0_02_lambda_min": float(eig_pinned[0]),
        "uniform_ring_low_k_fit_slope": low_k_slope,
        "wave_energy_initial": energy_initial,
        "wave_energy_final": energy_final,
        "wave_energy_relative_drift": (energy_final - energy_initial) / energy_initial,
        "triplet_mass_eigenvalues": mass_eigenvalues.tolist(),
        "triplet_after_delta_0_1_eigenvalues": perturbed_eigenvalues.tolist(),
        "interpretation": (
            "Graph-Laplacian zero mode is protected by row-sum/global-shift "
            "symmetry in this toy model. No photon, Maxwell field, gauge "
            "symmetry, or universal radiation law is derived."
        ),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
