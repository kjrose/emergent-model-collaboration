"""Synthetic, objectively verifiable independent-set tasks.

Keys are separate from model-facing prompts. Keep confirmatory instances and
keys private until collection has finished.
"""
import itertools
import json
import random
from pathlib import Path


def max_independent_set(n, edges):
    """Exact solver for small graphs. Return one maximum independent set."""
    neighbours = [0] * n
    for a, b in edges:
        neighbours[a] |= 1 << b
        neighbours[b] |= 1 << a
    for size in range(n, -1, -1):
        for vertices in itertools.combinations(range(n), size):
            mask = sum(1 << v for v in vertices)
            if all(not (neighbours[v] & mask) for v in vertices):
                return list(vertices)
    return []


def generate(seed, count, n=12, density=0.35):
    if not 2 <= n <= 18 or count < 1 or not 0 < density < 1:
        raise ValueError("Use 2 <= n <= 18, count >= 1 and 0 < density < 1")
    rng = random.Random(seed)
    tasks, keys = [], []
    for i in range(count):
        edges = [(a, b) for a in range(n) for b in range(a+1,n)
                 if rng.random() < density]
        task_id = f"mis-{seed}-{i+1:03d}"
        labels = [f"v{v:02d}" for v in range(n)]
        prompt = (
            "Find a maximum-cardinality independent set of this undirected graph. "
            "An independent set contains no pair joined by an edge. "
            "Return JSON only, with a 'vertices' array of vertex labels. "
            "Do not use outside tools or search.\n"
            "Vertices: " + ", ".join(labels) + "\nEdges: "
            + (", ".join(f"{labels[a]}--{labels[b]}" for a,b in edges) or "(none)")
        )
        witness = max_independent_set(n, edges)
        tasks.append({"id":task_id,"family":"maximum_independent_set",
                      "prompt":prompt,"vertices":labels,
                      "edges":[[labels[a],labels[b]] for a,b in edges]})
        keys.append({"id":task_id,"optimal_size":len(witness),
                     "example_witness":[labels[v] for v in witness]})
    return tasks, keys


def read_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def save_jsonl(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False)+"\n")
