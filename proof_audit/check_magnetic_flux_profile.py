#!/usr/bin/env python3
"""Exact finite audit of the flux orientation in the pinned SU(2)-gasket model.

Set ET_PATH to a checkout of RFT-SIRM/Evgeny-Theorem at the source revision
recorded in MAGNETIC_DECIMATION_COMPATIBILITY.md. Requires SymPy.
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))
from graph.sg_graph import sg_tree_graph_with_faces  # noqa: E402

C, S = sp.symbols("c s", real=True)
I = sp.I


def reversed_face_indices(level: int) -> list[int]:
    _vertices, _edges, faces = sg_tree_graph_with_faces(level)
    return [i for i, (a, _b, _c) in enumerate(faces) if a > _b]


def scalar_operator(level: int, face_oriented: bool) -> sp.Matrix:
    """One z-eigenchannel of the commuting SU(2) connection Laplacian.

    face_oriented=False reproduces the source: the same c - i*s phase is
    assigned in the increasing-vertex-index direction on every flux edge.
    face_oriented=True defines a separate comparison: every counterclockwise
    upward face has holonomy c - i*s.
    """
    vertices, edges, faces = sg_tree_graph_with_faces(level)
    n = len(vertices)
    degree = [0] * n
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1

    flux_phase: dict[tuple[int, int], sp.Expr] = {}
    for a, b, _c in faces:
        sign = 1 if a < b else -1
        phase = C - I * S * (sign if face_oriented else 1)
        flux_phase[tuple(sorted((a, b)))] = phase

    H = sp.zeros(n)
    for v, d in enumerate(degree):
        H[v, v] = d
    for u, v in edges:
        edge = (min(u, v), max(u, v))
        phase = flux_phase.get(edge, sp.Integer(1))
        H[edge[0], edge[1]] = -phase
        H[edge[1], edge[0]] = -sp.conjugate(phase)
    return H


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-level", type=int, default=5)
    args = parser.parse_args()
    if args.max_level < 1 or args.max_level > 5:
        raise SystemExit("--max-level must lie in 1..5 for the exact symbolic trace check")

    for m in range(1, args.max_level + 1):
        reversed_indices = reversed_face_indices(m)
        expected = (3 ** (m - 1) - 1) // 2
        assert len(reversed_indices) == expected, (m, reversed_indices, expected)
        assert all(i % 3 == 1 for i in reversed_indices), (m, reversed_indices)
        print(
            f"m={m}: faces={3**m}, positive={3**m-len(reversed_indices)}, "
            f"reversed={len(reversed_indices)}, reversed-axis=Y"
        )

        H_index = scalar_operator(m, face_oriented=False)
        H_face = scalar_operator(m, face_oriented=True)
        defect = sp.factor(sp.trace(H_index**4) - sp.trace(H_face**4))
        target = -16 * expected * S**2
        assert sp.expand(defect - target) == 0, (m, defect, target)
        print(f"  exact scalar fourth-trace difference: {defect}")

    print("Exact finite orientation and fourth-trace checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
