#!/usr/bin/env python3
"""Apply the DLSF infinitesimal determinant formula to the pinned SU(2) model.

Kassel--Levy, arXiv:2610.16963, Theorem 7.1 and Propositions 7.2--7.3,
give det(H_m(theta)) = theta^4 * T_m^2 * det(Gram_m) + O(theta^5)
for a rank-two local system near the trivial connection. The spanning-tree
factor T_m is common to the two configurations, so it cancels in the ratio.

This script computes the cycle-space Gram determinant from a reduced
incidence matrix, then independently compares that predicted ratio with
direct determinants of the pinned upstream matrices for the first three
levels and several small angles.
"""
from __future__ import annotations

import math
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))

from graph.sg_graph import expected_counts, sg_tree_graph_with_faces  # noqa: E402
from operators.operators import build_su2_bundle  # noqa: E402
from su2.su2_utils import PAULI, su2_rotation  # noqa: E402

THETAS = (2.0e-2, 1.0e-2, 5.0e-3)
GRAM_LEVELS = range(1, 7)
DIRECT_LEVELS = range(1, 4)
GRAM_POSITIVITY_TOL = 1.0e-12


def infinitesimal_one_form(level: int, commuting: bool):
    """Return the exact source-compatible A_e = +i sigma_axis/2 per flux edge.

    Edges are oriented from their smaller to their larger vertex index, which
    is the direction in which build_su2_bundle stores its U block. With the
    half-edge convention of Kassel--Levy, exp(-theta*A_e) is the stored U.
    """
    vertices, edges, faces = sg_tree_graph_with_faces(level)
    ordered_edges = [tuple(sorted(edge)) for edge in edges]
    edge_index = {edge: index for index, edge in enumerate(ordered_edges)}
    a = np.zeros((len(ordered_edges), 2, 2), dtype=complex)

    for face_index, (u, v, _w) in enumerate(faces):
        axis = 2 if commuting else face_index % 3
        edge = tuple(sorted((u, v)))
        generator = 0.5j * PAULI[axis]
        a[edge_index[edge]] = generator

        # Source convention: exp(-theta*A_e) is exactly its flux matrix.
        theta = 0.371
        predicted = (
            math.cos(theta / 2.0) * np.eye(2)
            - 1j * math.sin(theta / 2.0) * PAULI[axis]
        )
        from_generator = (
            math.cos(theta / 2.0) * np.eye(2)
            - 2.0 * math.sin(theta / 2.0) * generator
        )
        if np.max(np.abs(predicted - from_generator)) > 2.0e-14:
            raise AssertionError("Infinitesimal generator does not match the pinned SU(2) rotation.")

    return vertices, ordered_edges, a


def cycle_space_gram(level: int, commuting: bool):
    """Compute det Gram(P A_1, P A_2), where P projects onto graph cycles."""
    vertices, edges, a = infinitesimal_one_form(level, commuting)
    n_vertices, n_edges = len(vertices), len(edges)
    expected_v, expected_e, _ = expected_counts(level)
    if (n_vertices, n_edges) != (expected_v, expected_e):
        raise AssertionError("Pinned graph counts do not match expected_counts.")

    # The source graph is connected. Delete one incidence row to obtain a
    # full-row-rank reduced incidence matrix B.
    incidence = np.zeros((n_vertices - 1, n_edges), dtype=float)
    for edge_id, (u, v) in enumerate(edges):
        if u != 0:
            incidence[u - 1, edge_id] = -1.0
        if v != 0:
            incidence[v - 1, edge_id] = 1.0

    laplacian_reduced = incidence @ incidence.T
    # Columns are A_1 followed by A_2; each edge has a two-dimensional fibre.
    columns = np.concatenate((a[:, :, 0], a[:, :, 1]), axis=1)
    correction = np.linalg.solve(
        laplacian_reduced, incidence @ columns
    )
    projected = columns - incidence.T @ correction
    projected_a1 = projected[:, :2]
    projected_a2 = projected[:, 2:]

    gram = np.array([
        [np.vdot(projected_a1, projected_a1), np.vdot(projected_a1, projected_a2)],
        [np.vdot(projected_a2, projected_a1), np.vdot(projected_a2, projected_a2)],
    ], dtype=complex)
    gram = (gram + gram.conj().T) / 2.0
    eigenvalues = np.linalg.eigvalsh(gram)
    if eigenvalues[0] <= GRAM_POSITIVITY_TOL:
        raise AssertionError(
            f"Cycle-space Gram is not positive definite: level={level}, "
            f"commuting={commuting}, eigenvalues={eigenvalues}"
        )
    sign, logdet = np.linalg.slogdet(gram)
    if sign <= 0 or not np.isfinite(logdet):
        raise AssertionError("Invalid cycle-space Gram determinant.")

    return float(logdet), eigenvalues, gram


def direct_logdet_difference(level: int, theta: float) -> float:
    """Return log det H_NC(theta) - log det H_control(theta) from source matrices."""
    h_nc, _ = build_su2_bundle(level, theta, commuting=False)
    h_c, _ = build_su2_bundle(level, theta, commuting=True)
    sign_nc, log_nc = np.linalg.slogdet(h_nc)
    sign_c, log_c = np.linalg.slogdet(h_c)
    if sign_nc <= 0 or sign_c <= 0:
        raise AssertionError(
            f"Expected positive determinants at level={level}, theta={theta}."
        )
    return float(log_nc - log_c)


def check_triangle_normalization() -> None:
    """Calibrate the DLSF/cycle-Gram normalization on one twisted 3-cycle.

    The graph has three vertices and three edges. Only edge 0--1 carries
    exp(-i theta sigma_z/2). The direct determinant is
    (2 - 2 cos(theta/2))^2, while the raw cycle-space Gram determinant is
    1/144. Since the graph has T=3 spanning trees, T^2 * Gamma = 1/16.
    """
    edges = ((0, 1), (1, 2), (0, 2))
    incidence = np.array(
        [[-1.0, 0.0, -1.0], [1.0, -1.0, 0.0]], dtype=float
    )
    laplacian_reduced = incidence @ incidence.T
    projection = (
        np.eye(3)
        - incidence.T @ np.linalg.solve(laplacian_reduced, incidence)
    )

    a = np.zeros((3, 2, 2), dtype=complex)
    a[0] = 0.5j * PAULI[2]
    columns = np.concatenate((a[:, :, 0], a[:, :, 1]), axis=1)
    projected = projection @ columns
    gram = np.array(
        [
            [
                np.vdot(projected[:, :2], projected[:, :2]),
                np.vdot(projected[:, :2], projected[:, 2:]),
            ],
            [
                np.vdot(projected[:, 2:], projected[:, :2]),
                np.vdot(projected[:, 2:], projected[:, 2:]),
            ],
        ],
        dtype=complex,
    )
    sign, log_gram = np.linalg.slogdet((gram + gram.conj().T) / 2.0)
    if sign <= 0:
        raise AssertionError("The triangle cycle-space Gram must be positive.")
    gamma = math.exp(float(log_gram))
    tree_count = 3
    coefficient = tree_count**2 * gamma
    expected = 1.0 / 16.0
    if abs(coefficient - expected) > 2.0e-14:
        raise AssertionError(
            f"Triangle normalization mismatch: T^2 Gamma={coefficient}, "
            f"expected={expected}"
        )

    direct_errors = []
    for theta in (0.1, 0.05, 0.025):
        h = np.zeros((6, 6), dtype=complex)
        for vertex in range(3):
            h[2 * vertex : 2 * vertex + 2,
              2 * vertex : 2 * vertex + 2] = 2.0 * np.eye(2)
        for edge_id, (u, v) in enumerate(edges):
            transport = (
                su2_rotation(2, theta) if edge_id == 0 else np.eye(2)
            )
            h[2 * u : 2 * u + 2, 2 * v : 2 * v + 2] += -transport
            h[2 * v : 2 * v + 2, 2 * u : 2 * u + 2] += -transport.conj().T
        det_sign, log_det = np.linalg.slogdet(h)
        if det_sign <= 0:
            raise AssertionError("The twisted triangle determinant is not positive.")
        observed = math.exp(float(log_det)) / theta**4
        direct_errors.append(abs(observed - coefficient))
    if not (direct_errors[2] < direct_errors[1] < direct_errors[0]):
        raise AssertionError(
            f"Triangle finite-angle ratios do not converge to T^2 Gamma: {direct_errors}"
        )

    print(
        "Triangle normalization: Gamma=1/144, T=3, "
        f"T^2*Gamma={coefficient:.15g}; "
        f"finite-angle errors={direct_errors}"
    )


def main() -> int:
    print("Kassel--Levy DLSF infinitesimal coefficient: rank two (SU(2))")
    check_triangle_normalization()
    log_gram = {}
    for level in GRAM_LEVELS:
        values = {}
        for commuting in (False, True):
            value, eigs, _ = cycle_space_gram(level, commuting)
            values[commuting] = value
            label = "control" if commuting else "non-commuting"
            print(
                f"level={level}, {label}: log det Gram={value:.15g}, "
                f"Gram eigenvalues=({eigs[0]:.9g}, {eigs[1]:.9g})"
            )
        ratio = values[False] - values[True]
        n_spin = expected_counts(level)[1] + 3
        log_gram[level] = ratio
        print(
            f"  log infinitesimal determinant ratio={ratio:.15g}; "
            f"per spin degree={ratio / n_spin:.15g}; N={n_spin}"
        )

    print("Finite-angle verification of the DLSF leading coefficient:")
    max_error = 0.0
    for level in DIRECT_LEVELS:
        target = log_gram[level]
        errors = []
        for theta in THETAS:
            observed = direct_logdet_difference(level, theta)
            error = abs(observed - target)
            errors.append(error)
            max_error = max(max_error, error)
            print(
                f"  level={level}, theta={theta:.5g}: "
                f"direct logdet ratio={observed:.15g}, "
                f"cycle-space prediction={target:.15g}, "
                f"absolute error={error:.3e}"
            )
        if errors[-1] > errors[0] + 2.0e-7:
            raise AssertionError(
                f"Finite-angle ratio did not approach its infinitesimal limit: "
                f"level={level}, errors={errors}"
            )

    print(
        "DLSF cycle-space coefficient computed through level 6; "
        f"finite determinant-ratio check passed (max error={max_error:.3e})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
