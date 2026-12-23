#!/usr/bin/env python3
"""Exact Green-pairing audit for the three coloured flux-source fields.

For the pinned Sierpinski-gasket graph, q_a is the edge indicator of flux
edges whose face index is a modulo 3. With B the reduced incidence matrix,
b_a = B q_a and L = B B^T, define

    E_ab(m) = b_a^T L^{-1} b_b.

The exact Fraction-free checks cover levels 1--4; independent floating-point
checks cover levels 1--6. The all-level identities are proved in
CYCLE_GREEN_PAIR_RECURSION.md; this script regresses the base and local transfer data.
"""
from __future__ import annotations

import os
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))

from graph.sg_graph import expected_counts, sg_tree_graph_with_faces  # noqa: E402

EXACT_LEVELS = range(1, 5)
FLOAT_LEVELS = range(1, 7)
FLOAT_TOLERANCE = 2.0e-8


def source_data(level: int):
    """Build the reduced incidence matrix and three colours plus the special edge."""
    vertices, edges, faces = sg_tree_graph_with_faces(level)
    n_vertices, n_edges = len(vertices), len(edges)
    expected_vertices, expected_edges, expected_faces = expected_counts(level)
    if (n_vertices, n_edges, len(faces)) != (
        expected_vertices, expected_edges, expected_faces
    ):
        raise AssertionError("Pinned graph counts do not match expected_counts.")

    edge_index = {tuple(sorted(edge)): index for index, edge in enumerate(edges)}
    if len(edge_index) != len(edges):
        raise AssertionError("The pinned graph contains duplicate undirected edges.")

    incidence = np.zeros((n_vertices - 1, n_edges), dtype=float)
    sources = np.zeros((n_edges, 4), dtype=float)
    for edge_id, (u, v) in enumerate(edges):
        if u != 0:
            incidence[u - 1, edge_id] = -1.0
        if v != 0:
            incidence[v - 1, edge_id] = 1.0

    for face_index, (a, b, _c) in enumerate(faces):
        edge = tuple(sorted((a, b)))
        edge_id = edge_index[edge]
        colour = face_index % 3
        if sources[edge_id, colour] != 0.0:
            raise AssertionError("A flux edge was assigned more than once.")
        sources[edge_id, colour] = 1.0

    if int(np.sum(sources[:, :3])) != len(faces):
        raise AssertionError("Not every elementary face supplied one flux edge.")

    vertex_index = {point: index for index, point in enumerate(vertices)}
    c1 = vertex_index[(1.0, 0.0)]
    w_m = vertex_index[(round(1.0 - 2.0 ** (-level), 10), 0.0)]
    special_edge = edge_index[tuple(sorted((w_m, c1)))]
    sources[special_edge, 3] = 1.0
    if sources[special_edge, 1] != 1.0:
        raise AssertionError("The distinguished corner edge must have colour 1.")
    if int(np.sum(sources[:, 3])) != 1:
        raise AssertionError("The distinguished edge indicator must have one entry.")
    return vertices, edges, incidence, sources


def float_green_pairings(level: int) -> np.ndarray:
    """Compute the 4-by-4 Green-pairing matrix by a reduced-Laplacian solve."""
    _vertices, _edges, incidence, sources = source_data(level)
    divergence = incidence @ sources
    reduced_laplacian = incidence @ incidence.T
    potentials = np.linalg.solve(reduced_laplacian, divergence)
    green = divergence.T @ potentials
    return (green + green.T) / 2.0


def bareiss_solve_multiple(
    matrix: list[list[int]], right_hand_side: list[list[int]]
) -> list[list[Fraction]]:
    """Solve an integer nonsingular system exactly by fraction-free elimination."""
    n = len(matrix)
    n_rhs = len(right_hand_side[0])
    augmented = [
        list(matrix[i]) + list(right_hand_side[i]) for i in range(n)
    ]
    previous_pivot = 1

    for pivot_index in range(n - 1):
        pivot = augmented[pivot_index][pivot_index]
        if pivot == 0:
            raise ArithmeticError("Unexpected zero pivot in positive-definite Laplacian.")
        for row in range(pivot_index + 1, n):
            multiplier = augmented[row][pivot_index]
            for column in range(pivot_index + 1, n + n_rhs):
                numerator = (
                    augmented[row][column] * pivot
                    - multiplier * augmented[pivot_index][column]
                )
                quotient, remainder = divmod(numerator, previous_pivot)
                if remainder:
                    raise ArithmeticError("Bareiss division was not exact.")
                augmented[row][column] = quotient
            augmented[row][pivot_index] = 0
        previous_pivot = pivot

    solution = [
        [Fraction(0) for _ in range(n_rhs)] for _ in range(n)
    ]
    for rhs_index in range(n_rhs):
        for row in range(n - 1, -1, -1):
            remainder = Fraction(augmented[row][n + rhs_index])
            for column in range(row + 1, n):
                remainder -= Fraction(augmented[row][column]) * solution[column][rhs_index]
            solution[row][rhs_index] = remainder / Fraction(augmented[row][row])
    return solution


def exact_green_pairings(level: int) -> list[list[Fraction]]:
    """Compute the 4-by-4 colour/special-edge Green matrix exactly."""
    vertices, edges, faces = sg_tree_graph_with_faces(level)
    n_vertices, n_edges = len(vertices), len(edges)
    edge_index = {tuple(sorted(edge)): i for i, edge in enumerate(edges)}

    incidence = [[0 for _ in range(n_edges)] for _ in range(n_vertices - 1)]
    for edge_id, (u, v) in enumerate(edges):
        if u != 0:
            incidence[u - 1][edge_id] = -1
        if v != 0:
            incidence[v - 1][edge_id] = 1

    sources = [[0, 0, 0, 0] for _ in range(n_edges)]
    for face_index, (a, b, _c) in enumerate(faces):
        edge_id = edge_index[tuple(sorted((a, b)))]
        sources[edge_id][face_index % 3] = 1

    vertex_index = {point: index for index, point in enumerate(vertices)}
    c1 = vertex_index[(1.0, 0.0)]
    w_m = vertex_index[(round(1.0 - 2.0 ** (-level), 10), 0.0)]
    special_edge = edge_index[tuple(sorted((w_m, c1)))]
    sources[special_edge][3] = 1
    if sources[special_edge][1] != 1:
        raise AssertionError("The distinguished corner edge must have colour 1.")

    n_rows = n_vertices - 1
    reduced_laplacian = [
        [
            sum(incidence[i][edge] * incidence[j][edge] for edge in range(n_edges))
            for j in range(n_rows)
        ]
        for i in range(n_rows)
    ]
    divergence = [
        [
            sum(incidence[i][edge] * sources[edge][axis] for edge in range(n_edges))
            for axis in range(4)
        ]
        for i in range(n_rows)
    ]
    potentials = bareiss_solve_multiple(reduced_laplacian, divergence)
    green = [
        [
            sum(
                Fraction(divergence[row][a]) * potentials[row][b]
                for row in range(n_rows)
            )
            for b in range(4)
        ]
        for a in range(4)
    ]
    return green


def expected_off_diagonal(level: int) -> tuple[Fraction, Fraction, Fraction]:
    return (
        Fraction(-1, 18),
        Fraction(3 ** (level - 1), 9),
        Fraction(1, 9),
    )


def main() -> int:
    print(
        "Cycle-source Green pairings: exact levels 1--4, "
        "floating levels 1--6"
    )
    max_error = 0.0
    for level in FLOAT_LEVELS:
        green = float_green_pairings(level)
        observed = (green[0, 1], green[0, 2], green[1, 2])
        expected = tuple(float(x) for x in expected_off_diagonal(level))
        errors = tuple(abs(a - b) for a, b in zip(observed, expected))

        local_observed = (green[0, 3], green[2, 3])
        local_expected = (-1.0 / 18.0, 1.0 / 9.0)
        local_errors = tuple(
            abs(a - b) for a, b in zip(local_observed, local_expected)
        )
        all_errors = errors + local_errors
        max_error = max(max_error, *all_errors)
        scale = max(
            1.0,
            *(abs(x) for x in expected),
            *(abs(x) for x in local_expected),
        )
        if max(all_errors) > FLOAT_TOLERANCE * scale:
            raise AssertionError(
                f"Green-pairing/local-transfer check failed at level {level}: "
                f"colour={observed}, expected_colour={expected}, "
                f"local={local_observed}, expected_local={local_expected}, "
                f"errors={all_errors}"
            )

        lambda_difference = 0.5 * sum(observed)
        exact_formula = (2 * 3 ** (level - 1) + 1) / 36.0
        if abs(lambda_difference - exact_formula) > FLOAT_TOLERANCE * max(
            1.0, abs(exact_formula)
        ):
            raise AssertionError(
                f"Derived Gram difference failed at level {level}: "
                f"{lambda_difference} != {exact_formula}"
            )

        if level in EXACT_LEVELS:
            exact = exact_green_pairings(level)
            exact_observed = (exact[0][1], exact[0][2], exact[1][2])
            exact_expected = expected_off_diagonal(level)
            exact_local = (exact[0][3], exact[2][3])
            exact_local_expected = (Fraction(-1, 18), Fraction(1, 9))
            if exact_observed != exact_expected:
                raise AssertionError(
                    f"Exact colour Green-pair identity failed at level {level}: "
                    f"{exact_observed} != {exact_expected}"
                )
            if exact_local != exact_local_expected:
                raise AssertionError(
                    f"Exact local transfer identity failed at level {level}: "
                    f"{exact_local} != {exact_local_expected}"
                )
            print(
                f"level={level}: exact E01={exact[0][1]}, "
                f"E02={exact[0][2]}, E12={exact[1][2]}, "
                f"E0e={exact[0][3]}, E2e={exact[2][3]}, "
                f"delta_lambda={Fraction(1, 2) * sum(exact_observed)}"
            )
        else:
            print(
                f"level={level}: E01={observed[0]:.12g}, "
                f"E02={observed[1]:.12g}, E12={observed[2]:.12g}, "
                f"E0e={local_observed[0]:.12g}, "
                f"E2e={local_observed[1]:.12g}, "
                f"delta_lambda={lambda_difference:.12g}"
            )

    print(
        "Green-pair and local edge-transfer regressions passed: "
        "exact levels 1--4, floating levels 5--6; "
        f"maximum floating error={max_error:.3e}. "
        "The all-level induction is proved in CYCLE_GREEN_PAIR_RECURSION.md."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
