#!/usr/bin/env python3
"""Finite-level survey for Q8 and C4 graph-Artin determinant roots.

The all-level proof is in proof_audit/GRAPH_ARTIN_POLE_DISTRIBUTION.md.
This script checks the pinned graph structure and computes finite roots as
numerical diagnostics; it does not claim convergence of the limiting measure.
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.linalg import eigvals

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))

from graph.sg_graph import sg_tree_graph_with_faces  # noqa: E402
from operators.operators import build_su2_bundle  # noqa: E402

GAP = 2.0 - math.sqrt(3.0)
ROOT_LOWER = (math.sqrt(7.0) - 2.0) / 3.0
ROOT_UPPER = 2.0 + math.sqrt(5.0)
ROOT_SEPARATION = 1.0 / 7.0


def enumerate_simple_cycles(adjacency: list[set[int]], length: int):
    cycles = []
    for start in range(len(adjacency)):
        def extend(path: list[int]) -> None:
            if len(path) == length:
                if start in adjacency[path[-1]] and path[1] < path[-1]:
                    cycles.append(tuple(path))
                return
            for nxt in sorted(adjacency[path[-1]]):
                if nxt > start and nxt not in path:
                    extend(path + [nxt])
        extend([start])
    return cycles


def shortest_path_length(adjacency: list[set[int]], source: int, target: int) -> int:
    queue = [(source, 0)]
    seen = {source}
    for vertex, distance in queue:
        if vertex == target:
            return distance
        for neighbour in adjacency[vertex]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append((neighbour, distance + 1))
    raise AssertionError(f"no path between {source} and {target}")


def qmul(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (
        a*e-b*f-c*g-d*h,
        a*f+b*e+c*h-d*g,
        a*g-b*h+c*e+d*f,
        a*h+b*g-c*f+d*e,
    )


def qinv(q):
    return (q[0], -q[1], -q[2], -q[3])


Q_ONE = (1, 0, 0, 0)
Q_AXES = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
C4_REAL = (1, 0, -1, 0)


def exact_four_cycle_sum(cycles, degree, boundary, faces):
    flux = {
        tuple(sorted((a, b))): index % 3
        for index, (a, b, _c) in enumerate(faces)
    }
    total = Fraction(0, 1)
    boundary_delta = {}
    for cycle in cycles:
        q_holonomy = Q_ONE
        c4_exponent = 0
        flux_count = 0
        for source, target in zip(cycle, cycle[1:] + cycle[:1]):
            key = tuple(sorted((source, target)))
            if key not in flux:
                continue
            axis = Q_AXES[flux[key]]
            if source < target:
                edge_q = axis
                c4_exponent += 1
            else:
                edge_q = qinv(axis)
                c4_exponent -= 1
            q_holonomy = qmul(q_holonomy, edge_q)
            flux_count += 1
        delta = q_holonomy[0] - C4_REAL[c4_exponent % 4]
        denominator = math.prod(degree[v] - 1 for v in cycle)
        total += Fraction(delta, denominator)
        outer = [v for v in cycle if v in boundary]
        assert len(outer) <= 1
        if outer:
            assert outer[0] not in boundary_delta
            boundary_delta[outer[0]] = delta
            assert flux_count in (0, 2)
    assert len(boundary_delta) == 3
    assert sorted(boundary_delta.values()) == [-1, -1, 0]
    return total


def exact_graph_checks(level: int):
    vertices, edges, faces = sg_tree_graph_with_faces(level)
    n = len(vertices)
    edge_set = {tuple(sorted(edge)) for edge in edges}
    face_edge_union: set[tuple[int, int]] = set()
    for a, b, c in faces:
        cell = {tuple(sorted((a, b))), tuple(sorted((b, c))), tuple(sorted((c, a)))}
        assert len(cell) == 3 and face_edge_union.isdisjoint(cell)
        face_edge_union.update(cell)

    F = 3**level
    E = 3 * F
    V = (3 * F + 3) // 2
    assert (len(vertices), len(edges), len(faces)) == (V, E, F)
    assert face_edge_union == edge_set

    lookup = {point: i for i, point in enumerate(vertices)}
    boundary = {lookup[p] for p in ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))}
    assert len(boundary) == 3

    degree = [0] * n
    adjacency = [set() for _ in range(n)]
    for a, b in edge_set:
        degree[a] += 1
        degree[b] += 1
        adjacency[a].add(b)
        adjacency[b].add(a)

    corners = sorted(boundary)
    for index, source in enumerate(corners):
        for target in corners[index + 1:]:
            assert shortest_path_length(adjacency, source, target) == 2**level

    assert all(degree[v] == 2 for v in boundary)
    assert all(degree[v] == 4 for v in range(n) if v not in boundary)
    assert not any(a in boundary and b in boundary for a, b in edge_set)
    assert sum(1 for a, b in edge_set if a in boundary or b in boundary) == 6

    triangles = enumerate_simple_cycles(adjacency, 3)
    four_cycles = enumerate_simple_cycles(adjacency, 4)
    assert len(triangles) == 4 * 3**(level - 1)
    assert len(four_cycles) == 3**level
    exact_T = exact_four_cycle_sum(four_cycles, degree, boundary, faces)
    assert exact_T == -Fraction(3**(level - 1) + 5, 81)

    weighted_sum = sum(
        (Fraction(1, (degree[a] - 1) * (degree[b] - 1)) for a, b in edge_set),
        Fraction(0, 1),
    )
    assert weighted_sum == Fraction(E + 12, 9)
    return vertices, edges, degree, boundary, F, triangles, four_cycles, exact_T


def check_triangle_holonomies(M: np.ndarray, triangles, d: int) -> None:
    for a, b, c in triangles:
        if d == 1:
            trace_value = complex(M[a, b] * M[b, c] * M[c, a])
        else:
            def block(i: int, j: int):
                return M[d*i:d*(i+1), d*j:d*(j+1)]
            trace_value = complex(np.trace(block(a, b) @ block(b, c) @ block(c, a)))
        assert abs(trace_value.real) < 2e-8, (a, b, c, trace_value)


def survey(level: int, label: str, H: np.ndarray, degree: list[int],
           boundary: set[int], triangles, F: int) -> None:
    d = 2 if H.shape[0] == 2 * len(degree) else 1
    n = d * len(degree)
    assert H.shape == (n, n)

    boundary_mask = np.zeros(n)
    for v in boundary:
        boundary_mask[d*v:d*(v+1)] = 1.0
    B = np.diag(boundary_mask)
    D = np.diag(np.repeat(np.asarray(degree, dtype=float), d))
    I = np.eye(n, dtype=complex)
    M = D - H
    assert np.max(np.abs(H-H.conj().T)) < 2e-9
    assert np.max(np.abs(M-M.conj().T)) < 2e-9

    Hplus = D + M
    assert np.min(np.linalg.eigvalsh(H)) >= GAP - 2e-8
    assert np.min(np.linalg.eigvalsh(Hplus)) >= GAP - 2e-8
    check_triangle_holonomies(M, triangles, d)

    qdiag = np.repeat(np.asarray(degree, dtype=float), d) - 1.0
    leading_diag = 3.0 - 2.0 * boundary_mask
    linear_coeff = H - 4.0 * I + 2.0 * B
    boundary_dofs = np.asarray(
        [d*v + spin for v in sorted(boundary) for spin in range(d)],
        dtype=int,
    )
    boundary_identity = np.eye(3*d, dtype=complex)
    for u in (0.37 + 0.19j, -0.21 + 0.31j, 0.81 + 0.07j):
        P = I - u*M + u*u*np.diag(qdiag)
        P_reconstructed = u*u*np.diag(leading_diag) + u*linear_coeff + I
        assert np.max(np.abs(P-P_reconstructed)) < 2e-8

        # Degree-two corners are the only difference from the bulk pencil.
        Q = I - u*M + 3*u*u*I
        P_boundary = Q - 2*u*u*B
        assert np.max(np.abs(P-P_boundary)) < 2e-8

        # Finite-dimensional determinant lemma for the boundary correction.
        w = 3*u + 1/u
        resolvent = np.linalg.inv(w*I - M)
        G = resolvent[np.ix_(boundary_dofs, boundary_dofs)]
        boundary_factor = boundary_identity - 2*u*G
        sign_p, log_p = np.linalg.slogdet(P)
        sign_q, log_q = np.linalg.slogdet(Q)
        sign_f, log_f = np.linalg.slogdet(boundary_factor)
        assert abs(log_p - log_q - log_f) < 3e-7
        assert abs(sign_p - sign_q*sign_f) < 3e-6

        Pminus = I + u*M + u*u*np.diag(qdiag)
        Pminus_reconstructed = (
            u*Hplus + (1-u)*(1-3*u)*I + 2*u*(1-u)*B
        )
        assert np.max(np.abs(Pminus-Pminus_reconstructed)) < 2e-8

    Ainv = np.diag(1.0 / leading_diag)
    Z = np.zeros_like(I)
    companion = np.block([[Z, I], [-Ainv, -Ainv @ linear_coeff]])
    roots = eigvals(companion, check_finite=False)
    assert len(roots) == 2*n

    modulus = np.abs(roots)
    gap_plus = float(np.min(np.abs(roots-1.0)))
    gap_minus = float(np.min(np.abs(roots+1.0)))
    assert np.min(modulus) >= ROOT_LOWER - 2e-5
    assert np.max(modulus) <= ROOT_UPPER + 2e-5
    assert gap_plus >= ROOT_SEPARATION - 2e-5
    assert gap_minus >= ROOT_SEPARATION - 2e-5

    expected_s2 = -d*(F+7)/3.0
    expected_log = -d*(len(degree)-3)*math.log(3.0)
    scale = max(1.0, 2*n)
    assert abs(np.sum(roots)) <= 2e-6*scale
    assert abs(np.sum(roots**2)-expected_s2) <= 2e-5*scale
    assert abs(np.sum(roots**3)) <= 2e-5*scale
    assert abs(np.sum(np.log(modulus))-expected_log) <= 2e-5*scale

    print(
        f"m={level} {label}: degree={2*n}, "
        f"min|u|={np.min(modulus):.9f}, max|u|={np.max(modulus):.9f}, "
        f"gap(+1)={gap_plus:.9f}, gap(-1)={gap_minus:.9f}"
    )
    fourth_mean = np.mean(roots**4)
    assert abs(fourth_mean.imag) < 2e-5
    print(
        f"  mean(u^2)={np.mean(roots**2).real:.9f}; "
        f"mean(u^4)={fourth_mean.real:.9f}; "
        f"mean(log|u|)={np.mean(np.log(modulus)):.9f}"
    )
    return float(fourth_mean.real)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-level", type=int, default=4)
    args = parser.parse_args()
    if not 1 <= args.max_level <= 4:
        raise SystemExit("--max-level must be between 1 and 4")

    print(f"uniform spectral gap={GAP:.15f}; pole-free radius={ROOT_SEPARATION}")
    for level in range(1, args.max_level+1):
        vertices, edges, degree, boundary, F, triangles, four_cycles, exact_T = exact_graph_checks(level)
        H_nc, _ = build_su2_bundle(level, math.pi, commuting=False)
        H_c, _ = build_su2_bundle(level, math.pi, commuting=True)
        plus_idx = np.arange(0, 2*len(vertices), 2)
        minus_idx = np.arange(1, 2*len(vertices), 2)
        H_c4_a = H_c[np.ix_(plus_idx, plus_idx)]
        H_c4_b = H_c[np.ix_(minus_idx, minus_idx)]
        assert np.max(np.abs(H_c[np.ix_(plus_idx, minus_idx)])) < 2e-8

        print(
            f"m={level}: V={len(vertices)}, E={len(edges)}, "
            f"F={F}, all simple 3-cycles={len(triangles)}"
        )
        q8_fourth = survey(level, "Q8", H_nc, degree, boundary, triangles, F)
        c4a_fourth = survey(level, "C4 character A", H_c4_a, degree, boundary, triangles, F)
        c4b_fourth = survey(level, "C4 character B", H_c4_b, degree, boundary, triangles, F)
        exact_difference = 4.0 * float(exact_T) / len(vertices)
        assert abs((q8_fourth - c4a_fourth) - exact_difference) < 3e-4
        assert abs(c4a_fourth - c4b_fourth) < 3e-4
        print(
            f"  exact four-cycle sum T_m={exact_T}; "
            f"Q8-C4 mean fourth moment={q8_fourth-c4a_fourth:.9f} "
            f"(exact {exact_difference:.9f})"
        )

    print("PASS: graph-Artin pole bounds and finite-level root diagnostics")


if __name__ == "__main__":
    main()
