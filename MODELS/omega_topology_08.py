#!/usr/bin/env python3
"""Omega-Topology-08: infer hidden functional relations from local event signals."""
import argparse
from collections import defaultdict, Counter
import numpy as np
import networkx as nx
import pandas as pd

def task_metrics(graph, demands, max_hops=7):
    successes = 0
    for source, target in demands:
        try:
            distance = nx.shortest_path_length(graph, source, target)
            successes += distance <= max_hops
        except nx.NetworkXNoPath:
            pass
    return successes / len(demands)

def simulate(seed, arm, ticks=220, n=30, n_train=6, n_holdout=2):
    rng = np.random.default_rng(seed)
    graph = nx.cycle_graph(n)
    candidates = list(nx.non_edges(graph))
    rng.shuffle(candidates)
    graph.add_edges_from(candidates[:15])
    demands = []
    while len(demands) < n_train + n_holdout:
        source, target = map(int, rng.choice(n, 2, replace=False))
        if (source, target) not in demands and (target, source) not in demands:
            demands.append((source, target))
    training, holdout = demands[:n_train], demands[n_train:]
    association_counts = defaultdict(Counter)
    inferred_pair_counts = Counter()
    all_success, holdout_success, connected, edge_counts = [], [], [], []
    inferred_edges_added = 0
    for tick in range(ticks):
        edges = list(graph.edges)
        if edges:
            graph.remove_edge(*edges[int(rng.integers(len(edges)))])
        if arm in ("inferred", "shuffled"):
            events = []
            for signature, (source, target) in enumerate(training):
                events.extend([(signature, source), (signature, target)])
            if arm == "shuffled":
                permutation = rng.permutation(len(training))
                events = [(signature, source) for signature, (source, target) in enumerate(training)]
                events += [(int(permutation[i]), training[i][1]) for i in range(len(training))]
            by_signature = defaultdict(list)
            for signature, node in events:
                by_signature[signature].append(node)
            for signature, nodes in by_signature.items():
                if len(nodes) == 2 and nodes[0] != nodes[1]:
                    pair = tuple(sorted(nodes))
                    association_counts[signature][pair] += 1
                    inferred_pair_counts[pair] += 1
        if arm == "random":
            missing = list(nx.non_edges(graph))
            if missing:
                graph.add_edge(*missing[int(rng.integers(len(missing)))])
        elif arm == "local":
            scores = Counter()
            for _ in range(6):
                current = int(rng.integers(n))
                trail = [current]
                for __ in range(7):
                    neighbors = list(graph.neighbors(current))
                    if not neighbors:
                        break
                    current = int(rng.choice(neighbors))
                    trail.append(current)
                for i, u in enumerate(trail):
                    for j in range(i + 2, min(len(trail), i + 5)):
                        v = trail[j]
                        if u != v and not graph.has_edge(u, v):
                            scores[tuple(sorted((u, v)))] += 1 / (j - i - 1)
            if scores:
                maximum = max(scores.values())
                tied = [edge for edge, score in scores.items() if score == maximum]
                graph.add_edge(*tied[int(rng.integers(len(tied)))])
        elif arm in ("inferred", "shuffled"):
            eligible = [(pair, count) for pair, count in inferred_pair_counts.items()
                        if count >= 2 and not graph.has_edge(*pair)]
            if eligible:
                maximum = max(count for pair, count in eligible)
                tied = [pair for pair, count in eligible if count == maximum]
                graph.add_edge(*tied[int(rng.integers(len(tied)))])
                inferred_edges_added += 1
        elif arm != "none":
            raise ValueError(arm)
        all_success.append(task_metrics(graph, training + holdout))
        holdout_success.append(task_metrics(graph, holdout))
        connected.append(nx.is_connected(graph))
        edge_counts.append(graph.number_of_edges())
    return {
        "seed": seed, "arm": arm,
        "mean_all_success": float(np.mean(all_success)),
        "final_all_success": float(all_success[-1]),
        "mean_holdout_success": float(np.mean(holdout_success)),
        "final_holdout_success": float(holdout_success[-1]),
        "connected_fraction": float(np.mean(connected)),
        "final_components": nx.number_connected_components(graph),
        "mean_edges": float(np.mean(edge_counts)),
        "final_edges": graph.number_of_edges(),
        "inferred_edges_added": inferred_edges_added,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--replicates", type=int, default=30)
    parser.add_argument("--ticks", type=int, default=220)
    parser.add_argument("--output", default="omega_topology_08_results.csv")
    args = parser.parse_args()
    rows = []
    for seed in range(88000, 88000 + args.replicates):
        for arm in ("none", "random", "local", "inferred", "shuffled"):
            rows.append(simulate(seed, arm, args.ticks))
    frame = pd.DataFrame(rows)
    frame.to_csv(args.output, index=False)
    metrics = ["mean_all_success", "final_all_success", "mean_holdout_success",
               "final_holdout_success", "connected_fraction", "final_components",
               "mean_edges", "final_edges", "inferred_edges_added"]
    print(frame.groupby("arm")[metrics].mean().round(4).to_string())
    print(f"Runs: {len(frame)}; paired seeds: {args.replicates}; ticks/run: {args.ticks}")
    print(f"Saved: {args.output}")

if __name__ == "__main__":
    main()
