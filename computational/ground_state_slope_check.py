#!/usr/bin/env python3
"""Checks behind Proposition 3 of proof_audit/RH_BRIDGE_RESEARCH.md.

For m = 1..5 this computes, in exact rational arithmetic, the cycle-space Gram eigenvalues
lambda^NC_m = (1/4) sum_a |P q_a|^2 and lambda^C_m = (1/4) |P sum_a q_a|^2, and compares
lambda_m / N_m (N_m the number of vertices) with the lowest eigenvalue of H_m(theta) / theta^2
at theta = 1e-3 (floating point, numpy).

Usage: ET_PATH=<Evgeny-Theorem checkout at the pinned revision> python3 computational/ground_state_slope_check.py
"""
import importlib.util
import os
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))
from operators.operators import build_su2_bundle  # noqa: E402

spec = importlib.util.spec_from_file_location("sg", UPSTREAM / "src" / "graph" / "sg_graph.py")
sg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sg)


def solve(a, rhs):
    n = len(a)
    mat = [row[:] + [c[i] for c in rhs] for i, row in enumerate(a)]
    for c in range(n):
        p = next(r for r in range(c, n) if mat[r][c] != 0)
        mat[c], mat[p] = mat[p], mat[c]
        inv = 1 / mat[c][c]
        mat[c] = [x * inv for x in mat[c]]
        for r in range(n):
            if r != c and mat[r][c] != 0:
                f = mat[r][c]
                mat[r] = [x - f * y for x, y in zip(mat[r], mat[c])]
    return [[mat[i][n + j] for i in range(n)] for j in range(len(rhs))]


def gram_eigenvalues(m):
    verts, edges, faces = sg.sg_tree_graph_with_faces(m)
    n = len(verts)
    root = min(range(n), key=lambda i: tuple(verts[i]))
    edge_list = sorted({tuple(sorted(e)) for e in edges})
    index = {e: i for i, e in enumerate(edge_list)}
    q = [[F(0)] * len(edge_list) for _ in range(3)]
    for i, f in enumerate(faces):
        q[i % 3][index[tuple(sorted((f[0], f[1])))]] = F(1)
    keep = [v for v in range(n) if v != root]
    pos = {v: i for i, v in enumerate(keep)}

    def boundary(x):
        out = [F(0)] * len(keep)
        for (a, b), xe in zip(edge_list, x):
            if xe:
                if a in pos:
                    out[pos[a]] -= xe
                if b in pos:
                    out[pos[b]] += xe
        return out

    lap = [[F(0)] * len(keep) for _ in keep]
    for a, b in edge_list:
        for u, v, s in ((a, a, 1), (b, b, 1), (a, b, -1), (b, a, -1)):
            if u in pos and v in pos:
                lap[pos[u]][pos[v]] += s
    sol = solve(lap, [boundary(x) for x in q])

    def coboundary(y):
        return [(y[pos[b]] if b in pos else 0) - (y[pos[a]] if a in pos else 0) for a, b in edge_list]

    proj = [[x - y for x, y in zip(q[a], coboundary(sol[a]))] for a in range(3)]
    dot = lambda u, v: sum(x * y for x, y in zip(u, v))  # noqa: E731
    total = [sum(col) for col in zip(*proj)]
    return n, sum(dot(p, p) for p in proj) / 4, dot(total, total) / 4


THETA = 1e-3
MAX_LEVEL = int(os.environ.get("RH_BRIDGE_MAX_LEVEL", "5"))
if not 1 <= MAX_LEVEL <= 5:
    raise SystemExit("RH_BRIDGE_MAX_LEVEL must be between 1 and 5")
for level in range(1, MAX_LEVEL + 1):
    n, nc, c = gram_eigenvalues(level)
    row = [level, n]
    for commuting, value in ((False, nc), (True, c)):
        h, _ = build_su2_bundle(level, THETA, commuting=commuting)
        low = np.linalg.eigvalsh(h)[0] / THETA ** 2
        exact = float(value / n)
        assert abs(low - exact) < 1e-3 * exact, (level, commuting, low, exact)
        row += [value, f"{exact:.6f}", f"{low:.6f}"]
    print(*row)
print("PASS: lowest eigenvalue / theta^2 equals lambda_m / N_m to relative accuracy 1e-3")
