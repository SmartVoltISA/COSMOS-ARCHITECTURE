"""3-D source-free Maxwell reference test for Ω-Light.

Python 3.10+, NumPy.
Run: python MODELS/maxwell_3d_reference_01.py

This solves the standard Maxwell equations in a periodic spectral box.
It is a reference/control model, NOT a derivation from Ω.
"""
import json
import numpy as np

N = 16
L = 2.0 * np.pi
dx = L / N
x = np.arange(N) * dx
X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
k = 2.0 * np.pi * np.fft.fftfreq(N, d=dx)
KX, KY, KZ = np.meshgrid(k, k, k, indexing="ij")
K = (KX, KY, KZ)


def derivative(a, axis):
    return np.fft.ifftn(1j * K[axis] * np.fft.fftn(a)).real


def curl(v):
    return np.array([
        derivative(v[2], 1) - derivative(v[1], 2),
        derivative(v[0], 2) - derivative(v[2], 0),
        derivative(v[1], 0) - derivative(v[0], 1),
    ])


def divergence(v):
    return derivative(v[0], 0) + derivative(v[1], 1) + derivative(v[2], 2)


def rhs(electric, magnetic):
    # Units: c = epsilon_0 = mu_0 = 1; no sources.
    return curl(magnetic), -curl(electric)


def rk4_step(electric, magnetic, dt):
    def shifted(e, b, slope, scale):
        return e + scale * slope[0], b + scale * slope[1]

    k1 = rhs(electric, magnetic)
    k2 = rhs(*shifted(electric, magnetic, k1, dt / 2.0))
    k3 = rhs(*shifted(electric, magnetic, k2, dt / 2.0))
    k4 = rhs(*shifted(electric, magnetic, k3, dt))
    e_next = electric + dt * (k1[0] + 2*k2[0] + 2*k3[0] + k4[0]) / 6.0
    b_next = magnetic + dt * (k1[1] + 2*k2[1] + 2*k3[1] + k4[1]) / 6.0
    return e_next, b_next


def energy(electric, magnetic):
    return 0.5 * np.mean(
        np.sum(electric * electric, axis=0)
        + np.sum(magnetic * magnetic, axis=0)
    )


def run_transverse_polarization(component):
    electric = np.zeros((3, N, N, N))
    magnetic = np.zeros_like(electric)
    electric[component] = np.cos(X)

    # Propagation along +x. B = x_hat cross E for c=1.
    if component == 1:
        magnetic[2] = np.cos(X)
        label = "E_y / B_z"
    elif component == 2:
        magnetic[1] = -np.cos(X)
        label = "E_z / -B_y"
    else:
        raise ValueError("Only the two transverse components y and z are tested.")

    initial_energy = energy(electric, magnetic)
    dt = 0.02
    steps = 500
    for _ in range(steps):
        electric, magnetic = rk4_step(electric, magnetic, dt)

    final_energy = energy(electric, magnetic)
    expected_profile = np.cos(X - dt * steps)
    phase_projection = np.mean(electric[component] * expected_profile) / np.mean(
        expected_profile * expected_profile
    )
    return {
        "polarization": label,
        "relative_energy_drift": float((final_energy - initial_energy) / initial_energy),
        "max_abs_div_E": float(np.max(np.abs(divergence(electric)))),
        "max_abs_div_B": float(np.max(np.abs(divergence(magnetic)))),
        "phase_projection_amplitude": float(phase_projection),
    }


def gauge_invariance_test():
    # E = -partial_t A - grad(phi).
    # A' = A + grad(chi), phi' = phi - partial_t(chi).
    rng = np.random.default_rng(20261223)
    a = rng.normal(size=(3, N, N, N))
    dt_a = rng.normal(size=(3, N, N, N))
    phi = rng.normal(size=(N, N, N))
    dt_chi = rng.normal(size=(N, N, N))
    chi = rng.normal(size=(N, N, N))

    grad_phi = np.array([derivative(phi, axis) for axis in range(3)])
    e_before = -dt_a - grad_phi

    grad_chi = np.array([derivative(chi, axis) for axis in range(3)])
    grad_dt_chi = np.array([derivative(dt_chi, axis) for axis in range(3)])
    a_transformed = a + grad_chi
    dt_a_transformed = dt_a + grad_dt_chi
    phi_transformed = phi - dt_chi
    grad_phi_transformed = np.array([
        derivative(phi_transformed, axis) for axis in range(3)
    ])
    e_after = -dt_a_transformed - grad_phi_transformed
    return float(np.max(np.abs(e_after - e_before)))


def main():
    # For k=(1,0,0), k dot e=0 leaves y and z as independent
    # transverse basis directions. The longitudinal direction is x.
    results = {
        "model": "source-free Maxwell equations, periodic 3-D spectral grid",
        "grid": [N, N, N],
        "domain_length": L,
        "c": 1.0,
        "time_step": 0.02,
        "steps": 500,
        "elapsed_model_time": 10.0,
        "transverse_polarization_1": run_transverse_polarization(1),
        "transverse_polarization_2": run_transverse_polarization(2),
        "gauge_invariance_max_abs_error": gauge_invariance_test(),
        "interpretation": (
            "The reference Maxwell model exhibits two independent transverse "
            "polarizations and gauge-invariant E to numerical precision. "
            "These properties were supplied by Maxwell's equations and the "
            "chosen discretization; they have not been derived from Ω."
        ),
    }
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
