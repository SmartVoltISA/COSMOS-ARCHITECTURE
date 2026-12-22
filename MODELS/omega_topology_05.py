#!/usr/bin/env python3
"""OMEGA-TOPOLOGY-05: coupled agent/graph dynamics with parameter sweep.

Requires Python 3 and NumPy. Prints raw paired runs and aggregate summaries as JSON.
"""
import argparse
import collections
import itertools
import json
import numpy as np


def simulate(seed, reinforcement, decay, speed, mode, target_additions=None,
             n=32, walkers=8, ticks=500, window=5, add_every=5, prune=0.12):
    rng = np.random.default_rng(seed)
    adjacency = [set() for _ in range(n)]
    weights = {}
    # Permanent path scaffold: guarantees connectivity but contributes no cycles.
    for u in range(n - 1):
        v = u + 1
        adjacency[u].add(v)
        adjacency[v].add(u)
        weights[(u, v)] = 1.0

    positions = rng.integers(0, n, size=walkers)
    histories = [
        collections.deque([int(position)], maxlen=window + 1)
        for position in positions
    ]
    births = {}
    completed_lifetimes = []
    birth_cycle_lengths = []
    created = deleted = 0

    random_schedule = (
        set(np.linspace(0, ticks - 1, target_additions, dtype=int))
        if mode == "random" and target_additions else set()
    )

    triangle_series = []
    cycle_rank_series = []
    dynamic_edge_snapshots = []

    for t in range(ticks):
        traversed = []
        for _ in range(speed):
            for walker in range(walkers):
                u = int(positions[walker])
                neighbors = sorted(adjacency[u])
                probabilities = np.array([
                    max(weights[(min(u, v), max(u, v))], 0.01)
                    for v in neighbors
                ], dtype=float)
                probabilities /= probabilities.sum()
                v = neighbors[int(rng.choice(len(neighbors), p=probabilities))]
                traversed.append((min(u, v), max(u, v)))
                positions[walker] = v
                histories[walker].append(v)

        for edge in list(weights):
            weights[edge] *= (1.0 - decay)
        for edge in traversed:
            weights[edge] = weights.get(edge, 0.0) + reinforcement

        for edge in list(births):
            if weights[edge] < prune:
                u, v = edge
                adjacency[u].remove(v)
                adjacency[v].remove(u)
                del weights[edge]
                completed_lifetimes.append(t - births.pop(edge))
                deleted += 1

        add_now = (
            t % add_every == 0 and
            (target_additions is None or created < target_additions)
        ) if mode in ("local", "shuffled") else (t in random_schedule)

        if add_now and (target_additions is None or created < target_additions):
            pair = None
            if mode in ("local", "shuffled"):
                scores = collections.Counter()
                for history in histories:
                    recent = list(history)
                    if mode == "shuffled" and len(recent) > 2:
                        past = recent[:-1].copy()
                        rng.shuffle(past)
                        recent = past + [recent[-1]]
                    for lag in range(2, len(recent) + 1):
                        u, v = recent[-lag], recent[-1]
                        if u != v and v not in adjacency[u]:
                            scores[(min(u, v), max(u, v))] += 1.0 / (lag - 1)
                if scores:
                    best = max(scores.values())
                    candidates = [edge for edge, score in scores.items() if score == best]
                    pair = candidates[int(rng.integers(len(candidates)))]
            else:
                for _ in range(300):
                    u, v = sorted(rng.choice(n, 2, replace=False))
                    if v not in adjacency[u]:
                        pair = (int(u), int(v))
                        break

            if pair is not None:
                u, v = pair
                distance = {u: 0}
                queue = [u]
                for x in queue:
                    if v in distance:
                        break
                    for y in adjacency[x]:
                        if y not in distance:
                            distance[y] = distance[x] + 1
                            queue.append(y)
                birth_cycle_lengths.append(distance.get(v, 0) + 1)
                adjacency[u].add(v)
                adjacency[v].add(u)
                weights[pair] = 0.5
                births[pair] = t
                created += 1

        if t % 25 == 24:
            triangles = sum(
                1 for u in range(n) for v in adjacency[u] if v > u
                for w in adjacency[v] if w > v and w in adjacency[u]
            )
            triangle_series.append(triangles)
            cycle_rank_series.append(len(weights) - n + 1)
            # Exclude the permanent scaffold from persistence measurement.
            dynamic_edge_snapshots.append(frozenset(births))

    observed_lifetimes = completed_lifetimes + [
        ticks - births[edge] for edge in births
    ]
    jaccards = [
        len(a & b) / len(a | b) if a | b else 1.0
        for a, b in zip(dynamic_edge_snapshots, dynamic_edge_snapshots[1:])
    ]

    return {
        "seed": seed,
        "reinforcement": reinforcement,
        "decay": decay,
        "speed": speed,
        "mode": mode,
        "created": created,
        "deleted": deleted,
        "surviving": len(births),
        "cycle_rank": len(weights) - n + 1,
        "triangles": triangle_series[-1],
        "mean_triangles": float(np.mean(triangle_series)),
        "mean_lifetime_observed": float(np.mean(observed_lifetimes)) if observed_lifetimes else 0.0,
        "median_lifetime_observed": float(np.median(observed_lifetimes)) if observed_lifetimes else 0.0,
        "mean_birth_cycle_length": float(np.mean(birth_cycle_lengths)) if birth_cycle_lengths else 0.0,
        "dynamic_edge_persistence_jaccard": float(np.mean(jaccards)) if jaccards else 1.0,
        "connected": True
    }


def summarize(runs):
    groups = collections.defaultdict(list)
    for run in runs:
        groups[(run["reinforcement"], run["decay"], run["speed"], run["mode"])].append(run)
    output = []
    metrics = (
        "created", "deleted", "surviving", "cycle_rank", "triangles",
        "mean_triangles", "mean_lifetime_observed", "median_lifetime_observed",
        "mean_birth_cycle_length", "dynamic_edge_persistence_jaccard"
    )
    for key, rows in sorted(groups.items()):
        item = {
            "reinforcement": key[0], "decay": key[1], "speed": key[2],
            "mode": key[3], "replicates": len(rows)
        }
        for metric in metrics:
            item[metric] = float(np.mean([row[metric] for row in rows]))
        output.append(item)
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", nargs="+", type=int, default=list(range(7300, 7306)))
    parser.add_argument("--ticks", type=int, default=500)
    parser.add_argument("--nodes", type=int, default=32)
    parser.add_argument("--walkers", type=int, default=8)
    args = parser.parse_args()

    runs = []
    parameter_grid = itertools.product(
        (0.10, 0.25, 0.50),
        (0.005, 0.015, 0.030),
        (1, 2, 4)
    )
    for reinforcement, decay, speed in parameter_grid:
        for seed in args.seeds:
            local_probe = simulate(
                seed, reinforcement, decay, speed, "local",
                n=args.nodes, walkers=args.walkers, ticks=args.ticks
            )
            shuffled = simulate(
                seed, reinforcement, decay, speed, "shuffled",
                target_additions=local_probe["created"],
                n=args.nodes, walkers=args.walkers, ticks=args.ticks
            )
            # Match all three arms to the number of additions actually achieved
            # by the shuffled-history control.
            target = shuffled["created"]
            local = simulate(
                seed, reinforcement, decay, speed, "local",
                target_additions=target,
                n=args.nodes, walkers=args.walkers, ticks=args.ticks
            )
            random_control = simulate(
                seed, reinforcement, decay, speed, "random",
                target_additions=target,
                n=args.nodes, walkers=args.walkers, ticks=args.ticks
            )
            runs.extend((local, shuffled, random_control))

    result = {
        "experiment": "OMEGA-TOPOLOGY-05",
        "parameter_grid": {
            "reinforcement": [0.10, 0.25, 0.50],
            "decay": [0.005, 0.015, 0.030],
            "moves_per_structural_tick": [1, 2, 4],
            "seeds": args.seeds
        },
        "model": {
            "nodes": args.nodes, "walkers": args.walkers, "ticks": args.ticks,
            "initial_graph": "permanent path scaffold",
            "dynamic_edge_initial_weight": 0.5,
            "dynamic_edge_prune_threshold": 0.12,
            "history_window": 5,
            "local_add_attempt_every": 5,
            "shuffled_control": "shuffle past entries within each agent history window; keep current endpoint fixed",
            "random_control": "uniformly sampled missing vertex pair"
        },
        "paired_run_count": len(runs) // 3,
        "total_model_runs": len(runs),
        "runs": runs,
        "summary": summarize(runs),
        "interpretation_limit": (
            "Toy graph dynamics only. A permanent path scaffold guarantees connectivity. "
            "The local rule is temporal co-activation, not a derivation from Ω. "
            "The shuffled control preserves each history-window multiset but destroys its order. "
            "Observed lifetimes include right-censored surviving edges. No physical theory is derived."
        )
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
