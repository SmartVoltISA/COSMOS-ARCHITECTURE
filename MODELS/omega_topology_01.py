#!/usr/bin/env python3
"""Discrete gauge-like invariance test on periodic cubical 3-tori.

This is a mathematical/topological toy model, not a derivation of electromagnetism.
Only NumPy is required.
"""
from __future__ import annotations
import argparse
import json
import numpy as np


def build_torus(n: int):
    vertices = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    vertex_id = {v: i for i, v in enumerate(vertices)}
    edges = []
    for v in vertices:
        for axis in range(3):
            w = list(v)
            w[axis] = (w[axis] + 1) % n
            edges.append((v, axis, vertex_id[tuple(w)]))
    edge_id = {(v, axis): i for i, (v, axis, _) in enumerate(edges)}
    faces = [(v, a, b) for v in vertices for a, b in ((0, 1), (0, 2), (1, 2))]

    d0 = np.zeros((len(edges), len(vertices)), dtype=float)
    for ei, (v, _axis, target) in enumerate(edges):
        d0[ei, vertex_id[v]] = -1.0
        d0[ei, target] = 1.0

    d1 = np.zeros((len(faces), len(edges)), dtype=float)
    for fi, (v, a, b) in enumerate(faces):
        va = list(v); va[a] = (va[a] + 1) % n; va = tuple(va)
        vb = list(v); vb[b] = (vb[b] + 1) % n; vb = tuple(vb)
        d1[fi, edge_id[(v, a)]] += 1.0
        d1[fi, edge_id[(va, b)]] += 1.0
        d1[fi, edge_id[(vb, a)]] -= 1.0
        d1[fi, edge_id[(v, b)]] -= 1.0
    return d0, d1, vertices, edges


def run_case(n: int, seed: int) -> dict:
    rng = np.random.default_rng(seed + n)
    d0, d1, vertices, edges = build_torus(n)
    chi = rng.normal(size=len(vertices))
    potential = rng.normal(size=len(edges))
    field = d1 @ potential
    transformed = potential + d0 @ chi
    transformed_field = d1 @ transformed

    edge_id = {(v, axis): i for i, (v, axis, _) in enumerate(edges)}
    cycles = [
        [edge_id[((x, y, z), 0)] for x in range(n)]
        for y in range(n) for z in range(n)
    ]
    holonomy = np.array([potential[c].sum() for c in cycles])
    transformed_holonomy = np.array([transformed[c].sum() for c in cycles])

    # Negative control: deliberately corrupt one face-edge incidence.
    broken_d1 = d1.copy()
    broken_d1[0, 0] += 0.125
    broken_chain_error = float(np.max(np.abs(broken_d1 @ d0)))
    broken_gauge_error = float(np.max(np.abs(
        broken_d1 @ (potential + d0 @ chi) - broken_d1 @ potential
    )))

    rank_d0 = int(np.linalg.matrix_rank(d0))
    rank_d1 = int(np.linalg.matrix_rank(d1))
    return {
        "N": n,
        "vertices": len(vertices),
        "edges": len(edges),
        "faces": 3 * len(vertices),
        "max_abs_d1_d0": float(np.max(np.abs(d1 @ d0))),
        "max_abs_gauge_field_error": float(np.max(np.abs(transformed_field - field))),
        "max_abs_x_cycle_holonomy_error": float(np.max(np.abs(transformed_holonomy - holonomy))),
        "rank_d0": rank_d0,
        "rank_d1": rank_d1,
        "first_betti_b1": int(len(edges) - rank_d1 - rank_d0),
        "negative_control_max_abs_d1_d0": broken_chain_error,
        "negative_control_gauge_error": broken_gauge_error,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", nargs="+", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--seed", type=int, default=20261223)
    args = parser.parse_args()
    if any(n < 2 for n in args.sizes):
        parser.error("all lattice sizes must be >= 2")
    output = {
        "experiment": "OMEGA-TOPOLOGY-01",
        "seed": args.seed,
        "model": "periodic cubical 3-torus; vertex 0-cochains, edge 1-cochains, face 2-cochains",
        "cases": [run_case(n, args.seed) for n in args.sizes],
        "interpretation_limit": (
            "Gauge-like invariance follows from the imposed incidence identity d1*d0=0; "
            "this experiment does not derive Maxwell theory or physical electromagnetism."
        ),
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
