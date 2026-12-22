#!/usr/bin/env python3
"""Omega-Topology-09: local reward feedback and prediction-error repair.

Requires Python 3, numpy, networkx, pandas.
Exploratory toy model; target rewards are environmental feedback, not target labels
provided to the policy. Q values are shared across tasks and are not goal-conditioned.
"""
import argparse
from collections import Counter, defaultdict
import numpy as np
import networkx as nx
import pandas as pd

def episode(g, source, target, rng, qvals=None, qby=None, learn=False,
            failed_counts=None, epsilon=0.30, max_steps=24):
    current = source
    path = [current]
    failed = None
    reached = False
    for _ in range(max_steps):
        if qvals is None:
            neighbors = list(g.neighbors(current))
            if not neighbors:
                break
            nxt = int(neighbors[int(rng.integers(len(neighbors)))])
        else:
            remembered = qby.get(current, [])
            if remembered and rng.random() >= epsilon:
                values = [qvals[(current, v)] for v in remembered]
                best = max(values)
                choices = [v for v in remembered if abs(qvals[(current, v)] - best) < 1e-12]
                nxt = int(choices[int(rng.integers(len(choices)))])
                if not g.has_edge(current, nxt):
                    failed = tuple(sorted((current, nxt)))
                    if failed_counts is not None:
                        failed_counts[failed] += 1
                    break
            else:
                neighbors = list(g.neighbors(current))
                if not neighbors:
                    break
                nxt = int(neighbors[int(rng.integers(len(neighbors)))])
        path.append(nxt)
        current = nxt
        if current == target:
            reached = True
            break
    if learn and reached:
        # Reward is observed only at the terminal node. Successful path transitions
        # receive a temporally discounted local credit signal.
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            value = 0.92 ** (len(path) - 2 - i)
            if value > qvals.get((u, v), 0.0):
                qvals[(u, v)] = value
                if v not in qby[u]:
                    qby[u].append(v)
    return reached, path, failed

def simulate(seed, arm, ticks=100, n=24, n_train=6, n_holdout=2):
    rng = np.random.default_rng(seed)
    graph = nx.cycle_graph(n)
    non_edges = list(nx.non_edges(graph))
    rng.shuffle(non_edges)
    graph.add_edges_from(non_edges[:12])

    demands = []
    while len(demands) < n_train + n_holdout:
        s, t = map(int, rng.choice(n, 2, replace=False))
        if (s, t) not in demands and (t, s) not in demands:
            demands.append((s, t))
    train, holdout = demands[:n_train], demands[n_train:]

    qvals = {}
    qby = defaultdict(list)
    failed_counts = Counter()
    train_scores, holdout_scores, connected, edge_counts = [], [], [], []
    repairs = 0
    for _ in range(ticks):
        edges = list(graph.edges)
        if edges:
            graph.remove_edge(*edges[int(rng.integers(len(edges)))])

        if arm in ("feedback", "shuffled"):
            target_pool = [target for _, target in train]
            for source, target in train:
                learning_target = target
                if arm == "shuffled":
                    learning_target = int(target_pool[int(rng.integers(len(target_pool)))])
                _, _, failed = episode(graph, source, learning_target, rng,
                    qvals, qby, True, failed_counts)
                if failed and failed_counts[failed] >= 2 and not graph.has_edge(*failed):
                    graph.add_edge(*failed)
                    repairs += 1

        elif arm == "local":
            scores = Counter()
            for _walk in range(4):
                current = int(rng.integers(n))
                trail = [current]
                for _step in range(5):
                    neighbors = list(graph.neighbors(current))
                    if not neighbors:
                        break
                    current = int(neighbors[int(rng.integers(len(neighbors)))])
                    trail.append(current)
                for i, u in enumerate(trail):
                    for v in trail[i + 2:i + 4]:
                        if u != v and not graph.has_edge(u, v):
                            scores[tuple(sorted((u, v)))] += 1
            if scores:
                maximum = max(scores.values())
                ties = [edge for edge, score in scores.items() if score == maximum]
                graph.add_edge(*ties[int(rng.integers(len(ties)))])

        elif arm == "random":
            missing = list(nx.non_edges(graph))
            if missing:
                graph.add_edge(*missing[int(rng.integers(len(missing)))])
        elif arm != "none":
            raise ValueError(arm)

        # Evaluation does not update Q values.
        train_results, holdout_results = [], []
        policy = qvals if arm in ("feedback", "shuffled") else None
        memory = qby if policy is not None else None
        for source, target in train:
            success, _, _ = episode(graph, source, target, rng, policy, memory,
                                    False, None, epsilon=0.15, max_steps=24)
            train_results.append(success)
        for source, target in holdout:
            success, _, _ = episode(graph, source, target, rng, policy, memory,
                                    False, None, epsilon=0.15, max_steps=24)
            holdout_results.append(success)

        train_scores.append(np.mean(train_results))
        holdout_scores.append(np.mean(holdout_results))
        connected.append(nx.is_connected(graph))
        edge_counts.append(graph.number_of_edges())

    return {
        "seed": seed, "arm": arm,
        "mean_train_success": float(np.mean(train_scores)),
        "mean_holdout_success": float(np.mean(holdout_scores)),
        "connected_fraction": float(np.mean(connected)),
        "final_components": nx.number_connected_components(graph),
        "mean_edges": float(np.mean(edge_counts)),
        "final_edges": graph.number_of_edges(),
        "repair_edges_added": repairs,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--replicates", type=int, default=30)
    parser.add_argument("--ticks", type=int, default=100)
    parser.add_argument("--output", default="omega_topology_09_results.csv")
    args = parser.parse_args()
    rows = []
    for seed in range(99000, 99000 + args.replicates):
        for arm in ("none", "random", "local", "feedback", "shuffled"):
            rows.append(simulate(seed, arm, args.ticks))
    frame = pd.DataFrame(rows)
    frame.to_csv(args.output, index=False)
    columns = ["mean_train_success", "mean_holdout_success", "connected_fraction",
               "final_components", "mean_edges", "final_edges", "repair_edges_added"]
    print(frame.groupby("arm")[columns].mean().round(4).to_string())
    print(f"Runs: {len(frame)}; replicates: {args.replicates}; ticks/run: {args.ticks}")
    print(f"Saved {args.output}")

if __name__ == "__main__":
    main()
