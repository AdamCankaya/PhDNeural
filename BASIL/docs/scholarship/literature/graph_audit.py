"""Synthetic-only graph audit. No matrix input or research export interface."""
import argparse
import csv
import hashlib
import io
import itertools
import math
from pathlib import Path
import subprocess
import sys

import numpy as np


LABEL = "SYNTHETIC · DEVELOPMENT ONLY · INELIGIBLE FOR SCIENTIFIC EVIDENCE"
SHA = "f995d8ceb81224efa7f430e7165d80dcabc4f286593c1501ea05ae425bf53d77"
DRAWS = 128
FIXTURES = {
    "triangle": ("110", "011", "101"),
    "uneven": ("111110", "111000", "100100", "010010", "001001",
               "010000", "000010", "100001"),
    "isolate": ("11000", "01100", "00010", "00000"),
    "rigid": ("1111", "1110", "1100", "1000"),
    "empty": ("000", "000"),
    "full": ("111", "111"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def matrix(lines):
    return np.array([list(map(int, row)) for row in lines], dtype=np.int64)


def switches(a, seed, proposals):
    """Independent toy control. Sample two distinct occupied edges, count rejections."""
    rng = np.random.default_rng(seed)
    b = a.copy()
    edges = np.argwhere(b).tolist()
    if len(edges) < 2:
        return b
    pairs = rng.integers((len(edges), len(edges) - 1), size=(proposals, 2))
    for i, j in pairs.tolist():
        j += int(j >= i)
        r, c = edges[i]
        s, d = edges[j]
        if b[r, d] or b[s, c]:
            continue
        b[r, c] = b[s, d] = 0
        b[r, d] = b[s, c] = 1
        edges[i][1], edges[j][1] = d, c
    return b


def exact_triangle():
    # Each pathway omits one of three genes. Enumerate the entire column null.
    states = set()
    for omitted in itertools.product(range(3), repeat=3):
        b = np.ones((3, 3), dtype=np.int64)
        b[omitted, range(3)] = 0
        if np.all(b.sum(axis=1) == 2):
            states.add(b.tobytes())
    require(len(states) == 6, "triangle feasible set")
    return states


def upstream(path):
    # Run only the exact inspected, public, NumPy-only file, never a moving branch.
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == SHA, "wrong upstream bytes")
    namespace = {}
    exec(compile(raw, "<pinned Randomization_Function.py>", "exec"), namespace)
    return namespace["Pathway_Randomization"]


def check(a, b):
    require(b.shape == a.shape, "shape mismatch")
    require(np.isfinite(b).all() and np.isin(b, [0, 1]).all(), "nonbinary graph")
    return (int(a.sum()) == int(b.sum()),
            np.array_equal(a.sum(1), b.sum(1)),
            np.array_equal(a.sum(0), b.sum(0)))


def self_check():
    a = matrix(FIXTURES["triangle"])
    require(check(a, a)[1], "identity")
    for bad in (a[:, :2], a * 2, np.full(a.shape, np.nan)):
        try:
            check(a, bad)
        except ValueError:
            continue
        raise ValueError("malformed output accepted")
    require(check(a, matrix(("111", "111", "000"))) == (True, False, True),
            "one-sided column control")
    require(check(a, matrix(("110", "110", "110"))) == (True, True, False),
            "one-sided row control")
    return exact_triangle()

# Only literal fabricated fixtures cross the R process boundary.
def birewire(executable):
    names = ["triangle", "uneven", "isolate", "rigid"]
    fixtures = "".join("/".join(FIXTURES[name]) + "\n" for name in names)
    output = subprocess.run(
        [str(executable), "--vanilla", str(Path(__file__).with_suffix(".R")), str(DRAWS), *fixtures.splitlines()],
        capture_output=True, text=True, timeout=90, check=False,
    )
    if output.stderr:
        print(output.stderr[:600], file=sys.stderr)
    require(output.returncode == 0, f"R failed {output.returncode}: {output.stdout[:300]}")
    lines = output.stdout.splitlines()
    require(len(lines) == len(names)*DRAWS, f"R output count {len(lines)}")
    graphs = {}
    for i, name in enumerate(names):
        shape = matrix(FIXTURES[name]).shape
        graphs[name] = [np.array(list(line), dtype=np.int64).reshape(shape)
                        for line in lines[i*DRAWS:(i+1)*DRAWS]]
    return graphs


def summarize(name, method, a, outputs, repeats, states):
    edge_ok = row_ok = col_ok = both = unchanged = replay = 0
    seen, retained = set(), []
    require(len(outputs) == len(repeats) == DRAWS, "draw count")
    for b, repeat in zip(outputs, repeats, strict=True):
        e, r, c = check(a, b)
        require(np.array_equal(b, repeat), f"{name} {method} replay")
        replay += 1
        edge_ok += int(e)
        row_ok += int(r)
        col_ok += int(c)
        both += int(r and c)
        unchanged += int(np.array_equal(a, b))
        seen.add(b.tobytes())
        if a.sum():
            retained.append(int((a * b).sum()) / int(a.sum()))
        if method == "sparsity_50":
            require(b.sum() == a.size // 2, "target count")
        else:
            require(e, "edge mismatch")
        if method != "column" and method not in ("global", "sparsity_50"):
            require(r, "gene degree mismatch")
        if method != "row" and method not in ("global", "sparsity_50"):
            require(c, "pathway size mismatch")
    if method.startswith(("switch", "BiRewire")):
        if name in ("rigid", "full", "empty"):
            require(unchanged == DRAWS, "infeasible change")
        if name == "triangle":
            require(seen <= states, "invalid double-margin state")
        if name in ("triangle", "uneven"):
            require(len(seen) > 1, "trivial sampler")
    return [LABEL, name, method, int(a.sum()), DRAWS, edge_ok, row_ok, col_ok, both,
            unchanged, len(seen), replay,
            f"{math.fsum(retained)/DRAWS:.6f}" if retained else "undefined"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("rscript", type=Path)
    args = parser.parse_args()
    states = self_check()
    randomize = upstream(args.source)
    r_draws = birewire(args.rscript)
    r_replay = birewire(args.rscript)
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow("status fixture method original_edges draws edge_count_ok gene_degrees_ok "
                    "pathway_sizes_ok both_ok unchanged distinct replay_ok mean_retained".split())
    for name, lines in FIXTURES.items():
        a = matrix(lines)
        for method in ("column", "row", "global", "sparsity_50",
                       "switch_1E", "switch_10E", "switch_50E", "BiRewire_10E"):
            if method.startswith("BiRewire"):
                if name not in r_draws:
                    continue
                draws, repeats = r_draws[name], r_replay[name]
            else:
                batches = []
                for _ in range(2):
                    batch = []
                    for seed in range(DRAWS):
                        if method.startswith("switch"):
                            multiplier = int(method.split("_")[1][:-1])
                            b = switches(a, seed, multiplier * int(a.sum()))
                        else:
                            b = randomize(a, method.split("_")[0], sparsity=0.5, seed=seed)
                        require(np.array_equal(a, matrix(lines)), "input mutated")
                        batch.append(b)
                    batches.append(batch)
                draws, repeats = batches
            writer.writerow(summarize(name, method, a, draws, repeats, states))
    # Emit only after all checks pass. No timestamps, local paths or raw matrices.
    sys.stdout.buffer.write(out.getvalue().encode("utf-8"))


if __name__ == "__main__":
    main()
