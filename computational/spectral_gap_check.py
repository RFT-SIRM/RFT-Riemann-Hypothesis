#!/usr/bin/env python3
"""Checks behind Proposition 2 of proof_audit/RH_BRIDGE_RESEARCH.md (floating point diagnostic).

1. The edges of G_m are the disjoint union of the edges of the 3^m leaf triangles and the
   triangles cover all vertices (m = 1..7).
2. The smallest eigenvalue of the triangle operator equals g(theta) = 2 - 2 cos(d/3),
   d = dist(theta/2, 2 pi Z), for each rotation axis.
3. lambda_min(H_m) >= g(theta) for m <= 4, both connections, at random angles.

Usage: ET_PATH=<Evgeny-Theorem checkout at the pinned revision> python3 computational/spectral_gap_check.py
Needs numpy. Items 2 and 3 are floating-point checks; the proof is in the report.
"""
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem")) / "src"
sys.path.insert(0, str(SRC))
from graph.sg_graph import sg_tree_graph_with_faces  # noqa: E402
from operators.operators import build_su2_bundle  # noqa: E402
from su2.su2_utils import I2, su2_rotation  # noqa: E402

STRUCTURE_MAX_LEVEL = int(os.environ.get("RH_BRIDGE_STRUCTURE_MAX_LEVEL", "7"))
OPERATOR_MAX_LEVEL = int(os.environ.get("RH_BRIDGE_OPERATOR_MAX_LEVEL", "4"))
if not 1 <= STRUCTURE_MAX_LEVEL <= 7:
    raise SystemExit("RH_BRIDGE_STRUCTURE_MAX_LEVEL must be between 1 and 7")
if not 1 <= OPERATOR_MAX_LEVEL <= 4:
    raise SystemExit("RH_BRIDGE_OPERATOR_MAX_LEVEL must be between 1 and 4")

for m in range(1, STRUCTURE_MAX_LEVEL + 1):
    V, E, F = sg_tree_graph_with_faces(m)
    edges = {tuple(sorted(e)) for e in E}
    tri = [tuple(sorted(p)) for f in F for p in ((f[0], f[1]), (f[1], f[2]), (f[0], f[2]))]
    assert len(tri) == len(set(tri)) == len(edges) == 3 ** (m + 1) and set(tri) == edges
    assert len(F) == 3 ** m and {v for f in F for v in f} == set(range(len(V)))
print(f"structure: PASS (m = 1..{STRUCTURE_MAX_LEVEL})")


def triangle_min(u):
    h = np.zeros((6, 6), complex)
    for x in range(3):
        h[2 * x:2 * x + 2, 2 * x:2 * x + 2] = 2 * I2
    for a, b, mat in ((0, 1, u), (1, 2, I2), (0, 2, I2)):
        h[2 * a:2 * a + 2, 2 * b:2 * b + 2] -= mat
        h[2 * b:2 * b + 2, 2 * a:2 * a + 2] -= mat.conj().T
    return np.linalg.eigvalsh(h)[0]


rng = np.random.default_rng(1)
err, margin = 0.0, np.inf
for t in list(rng.uniform(0, 8 * np.pi, 40)) + [0.05, np.pi, 2 * np.pi, 3 * np.pi]:
    g = 2 - 2 * np.cos(abs((t / 2 + np.pi) % (2 * np.pi) - np.pi) / 3)
    for axis in range(3):
        err = max(err, abs(triangle_min(su2_rotation(axis, t)) - g))
    for m in range(1, OPERATOR_MAX_LEVEL + 1):
        for commuting in (False, True):
            h, _ = build_su2_bundle(m, t, commuting=commuting)
            margin = min(margin, np.linalg.eigvalsh(h)[0] - g)
print(f"triangle spectrum: max deviation {err:.2e}")
print(f"gap bound: smallest margin {margin:.2e}")
assert err < 1e-12 and margin > 0
print("PASS")
