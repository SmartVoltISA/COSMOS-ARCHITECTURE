#!/usr/bin/env python3
"""Ω-Topology-06: graph persistence, component repair, and route concentration.

Requires: Python 3, numpy, networkx, pandas.
The repair controller is an explicit mechanism, not spontaneous emergence.
"""
import argparse
import collections
import numpy as np
import networkx as nx
import pandas as pd

def run(seed, repair="none", alpha=0.25, decay=0.015, ticks=400,
        n=32, nagents=8, rounds=2, damage=True):
    rng = np.random.default_rng(seed)
    G = nx.cycle_graph(n)
    for u, v in G.edges:
        G[u][v]["w"] = 1.0
        G[u][v]["age"] = 0
    positions = [int(rng.integers(n)) for _ in range(nagents)]
    histories = [collections.deque([p], maxlen=6) for p in positions]
    visits = np.zeros(n, dtype=int)
    edge_traffic = collections.Counter()
    connected_ticks = 0
    recovery_ticks = None
    damaged = False
    damage_components = None
    repair_edges_added = 0
    max_components = 1
    min_giant = 1.0
    entropy_values = []
    concentration_values = []

    for tick in range(ticks):
        if damage and tick == 200:
            edges = list(G.edges)
            count = max(1, int(0.20 * len(edges)))
            for idx in rng.choice(len(edges), size=min(count, len(edges)), replace=False):
                u, v = edges[int(idx)]
                if G.has_edge(u, v):
                    G.remove_edge(u, v)
            damaged = True
            damage_components = nx.number_connected_components(G)

        for _ in range(rounds):
            for agent in range(nagents):
                p = positions[agent]
                visits[p] += 1
                neighbors = list(G.neighbors(p))
                if neighbors:
                    weights = np.array([G[p][q]["w"] for q in neighbors], dtype=float)
                    q = int(rng.choice(neighbors, p=weights / weights.sum()))
                    edge_traffic[tuple(sorted((p, q)))] += 1
                    G[p][q]["w"] += alpha
                    positions[agent] = q
                    histories[agent].append(q)
                else:
                    # Explicit mobility fallback for isolated agents.
                    q = int(rng.integers(n))
                    positions[agent] = q
                    histories[agent].append(q)

        for u, v in list(G.edges):
            G[u][v]["w"] *= (1.0 - decay)
            G[u][v]["age"] += 1
            if G[u][v]["w"] < 0.18:
                G.remove_edge(u, v)

        # Local co-activation edge formation; same in all experimental arms.
        if tick % 5 == 0:
            scores = collections.Counter()
            for history in histories:
                values = list(history)
                for lag in range(2, min(6, len(values) + 1)):
                    x, y = values[-1], values[-lag]
                    if x != y and not G.has_edge(x, y):
                        scores[tuple(sorted((x, y)))] += 1.0 / (lag - 1)
            if scores:
                pair = max(scores, key=lambda edge: scores[edge])
                G.add_edge(*pair, w=0.5, age=0)

        # Explicit repair intervention: one bridge per tick between the two
        # largest components. "targeted" uses high-visit endpoints; "random"
        # samples endpoints uniformly. "none" has no repair controller.
        components = sorted(nx.connected_components(G), key=len, reverse=True)
        if len(components) > 1 and repair in ("targeted", "random"):
            c1, c2 = components[0], components[1]
            if repair == "targeted":
                u = max(c1, key=lambda node: visits[node])
                v = max(c2, key=lambda node: visits[node])
            else:
                u = int(rng.choice(list(c1)))
                v = int(rng.choice(list(c2)))
            G.add_edge(u, v, w=0.5, age=0)
            repair_edges_added += 1

        components = list(nx.connected_components(G))
        component_count = len(components)
        max_components = max(max_components, component_count)
        min_giant = min(min_giant, max(map(len, components)) / n)
        if component_count == 1:
            connected_ticks += 1
            if damaged and damage_components is not None and damage_components > 1 and recovery_ticks is None:
                recovery_ticks = tick - 200

        visited = visits[visits > 0]
        probabilities = visited / visited.sum()
        entropy_values.append(float(-(probabilities * np.log(probabilities)).sum() / np.log(n))
                              if len(probabilities) > 1 else 0.0)
        traffic = np.array(list(edge_traffic.values()), dtype=float)
        concentration_values.append(float(traffic.max() / traffic.sum()) if traffic.size else 0.0)

    components = list(nx.connected_components(G))
    return {
        "seed": seed, "repair": repair, "damage": damage,
        "final_components": len(components),
        "final_giant_fraction": max(map(len, components)) / n,
        "connected_fraction": connected_ticks / ticks,
        "final_edges": G.number_of_edges(),
        "final_triangles": sum(nx.triangles(G).values()) // 3,
        "final_cycle_rank": G.number_of_edges() - n + len(components),
        "mean_visit_entropy": float(np.mean(entropy_values)),
        "final_edge_traffic_share": concentration_values[-1],
        "damage_components": damage_components,
        "recovery_ticks": recovery_ticks,
        "repair_edges_added": repair_edges_added,
        "max_components": max_components,
        "min_giant_fraction": min_giant,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=30)
    parser.add_argument("--output", default="omega_topology_06_results.csv")
    args = parser.parse_args()
    rows = []
    for seed in range(86000, 86000 + args.seeds):
        for arm in ("none", "random", "targeted"):
            rows.append(run(seed, repair=arm, damage=True))
        rows.append(run(seed + 10000, repair="none", damage=False))
    frame = pd.DataFrame(rows)
    frame.to_csv(args.output, index=False)
    summary = frame.groupby(["repair", "damage"]).mean(numeric_only=True).round(4)
    print(summary.to_string())
    print(f"\\nWrote {args.output}; runs={len(frame)}")

if __name__ == "__main__":
    main()
