#!/usr/bin/env python3
"""Differentiate the pinned boundary Schur recursion and check Stieltjes values.

The exact derivative series and its tail estimate are proved in
GRAPH_ARTIN_STIELTJES.md. Finite-level trace comparisons are diagnostics.
"""
from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
GAP = 2.0 - math.sqrt(3.0)
sys.path.insert(0, str(ROOT / "proof_audit"))

from check_boundary_schur_recursion import (  # noqa: E402
    assemble_augmented_response,
    assemble_corner_response,
    boundary_data,
    build_su2_bundle,
    direct_interior_logdet,
    direct_response,
    embed_response,
    flip_from_boundary_state,
    sg_tree_graph_with_faces,
    su2_rotation,
    vertex_dofs,
)


def schur_with_derivative(matrix, derivative, keep_vertices, vertex_count):
    """Schur complement and its derivative with respect to the mass."""
    keep = vertex_dofs(keep_vertices)
    all_dofs = np.arange(2 * vertex_count)
    mask = np.ones(2 * vertex_count, dtype=bool)
    mask[keep] = False
    eliminate = all_dofs[mask]

    kk = matrix[np.ix_(keep, keep)]
    ke = matrix[np.ix_(keep, eliminate)]
    ek = matrix[np.ix_(eliminate, keep)]
    ee = matrix[np.ix_(eliminate, eliminate)]
    dkk = derivative[np.ix_(keep, keep)]
    dke = derivative[np.ix_(keep, eliminate)]
    dek = derivative[np.ix_(eliminate, keep)]
    dee = derivative[np.ix_(eliminate, eliminate)]

    solved = np.linalg.solve(ee, ek)
    solved_dot = np.linalg.solve(ee, dek - dee @ solved)
    return kk - ke @ solved, dkk - dke @ solved - ke @ solved_dot


def initial_states(theta, mass, commuting):
    vertices, _edges, _faces = sg_tree_graph_with_faces(1)
    corners, neighbour = boundary_data(vertices, 1)
    h, _ = build_su2_bundle(1, theta, commuting=commuting)
    identity = np.eye(h.shape[0], dtype=complex)
    matrix = h + mass * identity

    response, response_dot = schur_with_derivative(
        matrix, identity, corners, len(vertices)
    )
    augmented, augmented_dot = schur_with_derivative(
        matrix, identity, corners + [neighbour], len(vertices)
    )

    keep = vertex_dofs(corners)
    mask = np.ones(matrix.shape[0], dtype=bool)
    mask[keep] = False
    interior = np.arange(matrix.shape[0])[mask]
    block = matrix[np.ix_(interior, interior)]
    base_dot = complex(np.trace(np.linalg.solve(block, np.eye(block.shape[0]))))
    return response, response_dot, augmented, augmented_dot, base_dot


def flip_with_derivative(augmented, augmented_dot, theta, commuting):
    """The copy-2 edge flip is independent of the mass parameter."""
    unitary = su2_rotation(2 if commuting else 1, theta)
    flipped = augmented.copy()
    flipped[6:8, 2:4] += unitary - unitary.conj().T
    flipped[2:4, 6:8] += unitary.conj().T - unitary
    return schur_with_derivative(flipped, augmented_dot, [0, 1, 2], 4)


def assemble_corner_with_derivative(response, response_dot, flipped,
                                    flipped_dot, mass):
    skeleton = np.zeros((12, 12), dtype=complex)
    skeleton_dot = np.zeros_like(skeleton)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton_dot, response_dot, [0, 3, 5])
    embed_response(skeleton, response, [3, 1, 4])
    embed_response(skeleton_dot, response_dot, [3, 1, 4])
    embed_response(skeleton, flipped, [5, 4, 2])
    embed_response(skeleton_dot, flipped_dot, [5, 4, 2])

    identity2 = np.eye(2, dtype=complex)
    for glue_vertex in (3, 4, 5):
        block = slice(2 * glue_vertex, 2 * glue_vertex + 2)
        skeleton[block, block] -= mass * identity2
        skeleton_dot[block, block] -= identity2

    glue_dofs = vertex_dofs([3, 4, 5])
    glue = skeleton[np.ix_(glue_dofs, glue_dofs)]
    glue_dot = skeleton_dot[np.ix_(glue_dofs, glue_dofs)]
    next_response, next_response_dot = schur_with_derivative(
        skeleton, skeleton_dot, [0, 1, 2], 6
    )
    return next_response, next_response_dot, glue, glue_dot


def assemble_augmented_with_derivative(response, response_dot, augmented,
                                       augmented_dot, flipped, flipped_dot,
                                       mass):
    skeleton = np.zeros((14, 14), dtype=complex)
    skeleton_dot = np.zeros_like(skeleton)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton_dot, response_dot, [0, 3, 5])
    embed_response(skeleton, augmented, [3, 1, 4, 6])
    embed_response(skeleton_dot, augmented_dot, [3, 1, 4, 6])
    embed_response(skeleton, flipped, [5, 4, 2])
    embed_response(skeleton_dot, flipped_dot, [5, 4, 2])

    identity2 = np.eye(2, dtype=complex)
    for glue_vertex in (3, 4, 5):
        block = slice(2 * glue_vertex, 2 * glue_vertex + 2)
        skeleton[block, block] -= mass * identity2
        skeleton_dot[block, block] -= identity2

    return schur_with_derivative(
        skeleton, skeleton_dot, [0, 1, 2, 6], 7
    )


def stieltjes_series(mass, commuting, terms):
    """Return m_sigma(4+mass) and the rigorous real/complex derivative tail."""
    parameter = complex(mass)
    if parameter.imag == 0.0:
        clearance = parameter.real + GAP
        if clearance <= 0:
            raise ValueError("real mass must be greater than -g")
        eta = clearance
    else:
        eta = abs(parameter.imag)

    theta = math.pi
    response, response_dot, augmented, augmented_dot, base_dot = initial_states(
        theta, parameter, commuting
    )
    total = base_dot / 9.0

    for level in range(1, terms + 1):
        flipped, flipped_dot = flip_with_derivative(
            augmented, augmented_dot, theta, commuting
        )
        response_next, response_dot_next, glue, glue_dot = (
            assemble_corner_with_derivative(
                response, response_dot, flipped, flipped_dot, parameter
            )
        )
        term = complex(np.trace(np.linalg.solve(glue, glue_dot)))
        if parameter.imag == 0.0:
            assert abs(term.imag) < 2e-8, (level, term)
            assert term.real >= -2e-9, (level, term)
        total += term / (3.0 ** (level + 2))

        augmented, augmented_dot = assemble_augmented_with_derivative(
            response, response_dot, augmented, augmented_dot,
            flipped, flipped_dot, parameter
        )
        response, response_dot = response_next, response_dot_next

    tail = (1.0 + 64.0 / eta**2) / (eta * 3.0 ** (terms + 1))
    if parameter.imag == 0.0:
        return float(complex(total).real), float(tail)
    return complex(total), float(tail)

def logdet_series(mass, commuting, terms):
    """Return the normalized logdet series and its rigorous Schur-series tail."""
    delta = mass + GAP
    if delta <= 0:
        raise ValueError("mass must be greater than -g")
    theta = math.pi
    vertices, _edges, _faces = sg_tree_graph_with_faces(1)
    corners, neighbour = boundary_data(vertices, 1)
    response = direct_response(1, theta, -mass, commuting, corners)
    augmented = direct_response(1, theta, -mass, commuting, corners + [neighbour])
    dirichlet = direct_interior_logdet(1, theta, -mass, commuting, corners)
    total = dirichlet / 9.0

    for level in range(1, terms + 1):
        flipped = flip_from_boundary_state(augmented, theta, commuting)
        response_next, glue_logdet = assemble_corner_response(
            response, flipped, -mass
        )
        augmented_next, _ = assemble_augmented_response(
            response, augmented, flipped, -mass
        )
        total += glue_logdet / (3.0 ** (level + 2))
        response, augmented = response_next, augmented_next

    constant = max(abs(math.log(delta)), math.log(8.0 + mass))
    return float(total), constant / (3.0 ** (terms + 1))


def finite_level_transform(level, mass, commuting, sector=None):
    """Return finite normalized traces for M and H, plus the rank bound."""
    vertices, edges, _faces = sg_tree_graph_with_faces(level)
    h, _ = build_su2_bundle(level, math.pi, commuting=commuting)
    vcount = len(vertices)
    degree = np.zeros(vcount, dtype=float)
    for source, target in edges:
        degree[source] += 1.0
        degree[target] += 1.0

    if sector is None:
        h_use = h
        diagonal_degree = np.repeat(degree, 2)
        corners, _ = boundary_data(vertices, level)
        boundary = vertex_dofs(corners)
        dimension = 2 * vcount
    else:
        indices = np.arange(sector, 2 * vcount, 2)
        h_use = h[np.ix_(indices, indices)]
        diagonal_degree = degree
        lookup = {point: i for i, point in enumerate(vertices)}
        boundary = np.asarray([
            lookup[(0.0, 0.0)], lookup[(1.0, 0.0)], lookup[(0.0, 1.0)]
        ], dtype=int)
        dimension = vcount

    identity = np.eye(dimension, dtype=complex)
    h_mass = h_use + mass * identity
    adjacency = np.diag(diagonal_degree) - h_use
    bulk = (4.0 + mass) * identity - adjacency

    projection = np.zeros((dimension, dimension), dtype=complex)
    projection[boundary, boundary] = 1.0
    decomposition_error = float(np.max(np.abs(bulk - h_mass - 2.0 * projection)))
    assert decomposition_error < 2e-9, decomposition_error

    transform_m = float(np.trace(np.linalg.solve(bulk, identity)).real / dimension)
    transform_h = float(np.trace(np.linalg.solve(h_mass, identity)).real / dimension)
    delta = mass + GAP
    if delta <= 0:
        raise ValueError("mass is below the proven spectral gap")
    rank_bound = 2.0 * len(boundary) / (dimension * delta**2)
    assert abs(transform_m - transform_h) <= rank_bound + 2e-10
    return transform_m, transform_h, rank_bound


def finite_complex_transform(level, parameter, commuting, sector=None):
    """Check the finite-rank resolvent identity at a nonreal spectral point."""
    parameter = complex(parameter)
    eta = abs(parameter.imag)
    if eta == 0:
        raise ValueError("complex resolvent regression requires nonzero imaginary part")

    vertices, edges, _faces = sg_tree_graph_with_faces(level)
    h, _ = build_su2_bundle(level, math.pi, commuting=commuting)
    vcount = len(vertices)
    degree = np.zeros(vcount, dtype=float)
    for source, target in edges:
        degree[source] += 1.0
        degree[target] += 1.0

    if sector is None:
        h_use = h
        diagonal_degree = np.repeat(degree, 2)
        corners, _ = boundary_data(vertices, level)
        boundary = vertex_dofs(corners)
        dimension = 2 * vcount
    else:
        indices = np.arange(sector, 2 * vcount, 2)
        h_use = h[np.ix_(indices, indices)]
        diagonal_degree = degree
        lookup = {point: i for i, point in enumerate(vertices)}
        boundary = np.asarray([
            lookup[(0.0, 0.0)], lookup[(1.0, 0.0)], lookup[(0.0, 1.0)]
        ], dtype=int)
        dimension = vcount

    identity = np.eye(dimension, dtype=complex)
    h_shifted = h_use + parameter * identity
    adjacency = np.diag(diagonal_degree) - h_use
    bulk = (4.0 + parameter) * identity - adjacency

    projection = np.zeros((dimension, dimension), dtype=complex)
    projection[boundary, boundary] = 1.0
    error = float(np.max(np.abs(bulk - h_shifted - 2.0 * projection)))
    assert error < 2e-9, error

    trace_bulk = np.trace(np.linalg.solve(bulk, identity)) / dimension
    trace_h = np.trace(np.linalg.solve(h_shifted, identity)) / dimension
    rank_bound = 2.0 * len(boundary) / (dimension * eta**2)
    assert abs(trace_bulk - trace_h) <= rank_bound + 2e-9
    return complex(trace_bulk), complex(trace_h), float(rank_bound)


def check_commuting_complex_characters(level, parameter):
    vertices, _edges, _faces = sg_tree_graph_with_faces(level)
    h, _ = build_su2_bundle(level, math.pi, commuting=True)
    vcount = len(vertices)
    plus = np.arange(0, 2 * vcount, 2)
    minus = np.arange(1, 2 * vcount, 2)
    assert np.max(np.abs(h[np.ix_(plus, minus)])) < 2e-9

    value_a = finite_complex_transform(level, parameter, True, sector=0)[0]
    value_b = finite_complex_transform(level, parameter, True, sector=1)[0]
    combined = finite_complex_transform(level, parameter, True)[0]
    assert abs(value_a - value_b) < 2e-8
    assert abs(combined - 0.5 * (value_a + value_b)) < 2e-8
    return 0.5 * (value_a + value_b)


def check_commuting_characters(level, mass):
    vertices, _edges, _faces = sg_tree_graph_with_faces(level)
    h, _ = build_su2_bundle(level, math.pi, commuting=True)
    vcount = len(vertices)
    plus = np.arange(0, 2 * vcount, 2)
    minus = np.arange(1, 2 * vcount, 2)
    assert np.max(np.abs(h[np.ix_(plus, minus)])) < 2e-9

    value_a = finite_level_transform(level, mass, True, sector=0)[0]
    value_b = finite_level_transform(level, mass, True, sector=1)[0]
    combined = finite_level_transform(level, mass, True)[0]
    assert abs(value_a - value_b) < 2e-9
    assert abs(combined - 0.5 * (value_a + value_b)) < 2e-9
    return 0.5 * (value_a + value_b)


def stieltjes_boundary_scan(points=41, terms=32):
    """Print Poisson-smoothed density profiles; diagnostic, not support proof."""
    edge = 2.0 + math.sqrt(3.0)
    grid = np.linspace(-edge, edge, points)
    threshold_fraction = 0.05
    print("BOUNDARY SCAN: Poisson-smoothed density only; not an exact support test")
    for label, commuting in (("Q8", False), ("C4 control", True)):
        for eta in (0.04, 0.02):
            density = []
            tail_max = 0.0
            for x in grid:
                value, tail = stieltjes_series(
                    complex(float(x - 4.0), eta), commuting, terms
                )
                density.append(max(0.0, -value.imag / math.pi))
                tail_max = max(tail_max, tail)
            density = np.asarray(density)
            peak = float(np.max(density))
            active = density >= threshold_fraction * peak
            bands = []
            start = None
            for index, enabled in enumerate(active):
                if enabled and start is None:
                    start = index
                if start is not None and (not enabled or index == len(active) - 1):
                    end = index if enabled and index == len(active) - 1 else index - 1
                    bands.append((float(grid[start]), float(grid[end])))
                    start = None
            print(
                f"  {label}, eta={eta:g}: peak={peak:.9g}, "
                f"max-series-tail<={tail_max:.3e}, "
                f"5%-of-peak bands={bands}"
            )
            print(
                "    samples="
                + ",".join(f"{x:.4f}:{rho:.6g}" for x, rho in zip(grid, density))
            )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-level", type=int, default=4)
    parser.add_argument("--series-terms", type=int, default=24)
    parser.add_argument("--boundary-scan", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.max_level <= 4:
        raise SystemExit("--max-level must be between 1 and 4")
    if not 8 <= args.series_terms <= 60:
        raise SystemExit("--series-terms must be between 8 and 60")

    for mass in (-0.1, 0.0, 1.0, 2.0, 4.0):
        delta = mass + GAP
        print(f"t={mass:g}, delta=t+g={delta:.9g}, w=4+t={4.0 + mass:g}:")
        for commuting in (False, True):
            value, tail = stieltjes_series(mass, commuting, args.series_terms)
            model = "C4 control" if commuting else "Q8"

            step = max(2e-6, 2e-4 * delta)
            plus, plus_tail = logdet_series(
                mass + step, commuting, args.series_terms
            )
            minus, minus_tail = logdet_series(
                mass - step, commuting, args.series_terms
            )
            finite_difference = (plus - minus) / (2.0 * step)
            allowed = tail + (plus_tail + minus_tail) / (2.0 * step) + 2e-5
            assert abs(value - finite_difference) <= allowed, (
                model, mass, value, finite_difference, allowed
            )
            print(
                f"  {model}: m_sigma={value:.15g}, series-tail<={tail:.3e}, "
                f"derivative cross-check error={abs(value-finite_difference):.3e}"
            )

            for level in range(1, args.max_level + 1):
                if commuting:
                    finite_m = check_commuting_characters(level, mass)
                else:
                    finite_m = finite_level_transform(level, mass, False)[0]
                _m, h_trace, rank_bound = finite_level_transform(
                    level, mass, commuting
                )
                print(
                    f"    m={level}, finite trace={finite_m:.15g}, "
                    f"H-resolvent={h_trace:.15g}, "
                    f"finite-rank bound={rank_bound:.3e}, "
                    f"|finite-limit|={abs(finite_m-value):.3e}"
                )

    for parameter in (0.25 + 0.15j, -0.1 + 0.35j, 1.0 + 0.6j):
        eta = abs(parameter.imag)
        print(f"complex t={parameter}, |Im t|={eta:g}:")
        for commuting in (False, True):
            value, tail = stieltjes_series(parameter, commuting, args.series_terms)
            model = "C4 control" if commuting else "Q8"
            print(
                f"  {model}: m_sigma={value}, "
                f"half-plane-series-tail<={tail:.3e}"
            )
            for level in range(1, args.max_level + 1):
                if commuting:
                    finite_value = check_commuting_complex_characters(level, parameter)
                else:
                    finite_value = finite_complex_transform(
                        level, parameter, False
                    )[0]
                _bulk, h_value, rank_bound = finite_complex_transform(
                    level, parameter, commuting
                )
                print(
                    f"    m={level}, finite trace={finite_value}, "
                    f"H-resolvent={h_value}, "
                    f"finite-rank bound={rank_bound:.3e}, "
                    f"|finite-limit|={abs(finite_value-value):.3e}"
                )

    if args.boundary_scan:
        stieltjes_boundary_scan()

    print("PASS: differentiated Schur series and finite-rank Stieltjes checks")


if __name__ == "__main__":
    main()
