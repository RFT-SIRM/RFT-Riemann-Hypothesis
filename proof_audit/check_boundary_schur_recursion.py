#!/usr/bin/env python3
"""Check boundary-response and Dirichlet-determinant recursions.

The graph and connection matrices are imported from the immutable
Evgeny-Theorem revision pinned in BOUNDARY_SCHUR_RECURSION.md.
The script compares recursive 6x6/8x8 Schur responses and scalar interior
log-determinants with direct full-matrix calculations through level 4.
This is a floating-point regression check, not a formal proof.
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))

from graph.sg_graph import sg_tree_graph_with_faces  # noqa: E402
from operators.operators import build_su2_bundle  # noqa: E402
from su2.su2_utils import su2_rotation  # noqa: E402

IDENTITY_2 = np.eye(2, dtype=complex)
OFFSETS = ((0.0, 0.0), (0.5, 0.0), (0.0, 0.5))
CASES = ((0.7, -1.37), (2.0, -0.7), (math.pi, -4.0), (math.pi / 2, -100.0), (math.pi / 2, -0.1), (math.pi / 2, -0.001), (math.pi / 2, -0.0))
RESPONSE_TOLERANCE = 2.0e-10
LOGDET_TOLERANCE = 2.0e-9


def face_gap(theta: float) -> float:
    """Exact local-face lower bound for the connection Laplacian."""
    delta = math.acos(math.cos(theta / 2.0))
    return 2.0 - 2.0 * math.cos(delta / 3.0)


def spectral_lower_bound(theta: float, mu: float) -> float:
    """Uniform lower spectral bound for H(theta)+mu I at the fixed angle."""
    return mu + face_gap(theta)


def boundary_data(vertices: list[tuple[float, float]], level: int):
    """Return the three outer corners and the flux neighbour of c1."""
    lookup = {point: i for i, point in enumerate(vertices)}
    corners = [
        lookup[(0.0, 0.0)],
        lookup[(1.0, 0.0)],
        lookup[(0.0, 1.0)],
    ]
    w = lookup[(round(1.0 - 2.0 ** (-level), 10), 0.0)]
    return corners, w


def copy_maps(level: int):
    """Map level-m vertices into the three exact affine copies in level m+1."""
    vertices, _edges, _faces = sg_tree_graph_with_faces(level)
    parent_vertices, _parent_edges, _parent_faces = sg_tree_graph_with_faces(
        level + 1
    )
    parent_index = {point: i for i, point in enumerate(parent_vertices)}
    maps = []
    for ox, oy in OFFSETS:
        maps.append(
            [
                parent_index[
                    (round(x * 0.5 + ox, 10), round(y * 0.5 + oy, 10))
                ]
                for x, y in vertices
            ]
        )
    return maps


def vertex_dofs(vertices: list[int]) -> np.ndarray:
    return np.asarray(
        [dof for vertex in vertices for dof in (2 * vertex, 2 * vertex + 1)],
        dtype=int,
    )


def schur_reduce(matrix: np.ndarray, keep_vertices: list[int], vertex_count: int):
    """Schur complement onto the specified ordered list of spin-2 vertices."""
    keep = vertex_dofs(keep_vertices)
    all_dofs = np.arange(2 * vertex_count)
    mask = np.ones(2 * vertex_count, dtype=bool)
    mask[keep] = False
    eliminate = all_dofs[mask]

    kk = matrix[np.ix_(keep, keep)]
    ke = matrix[np.ix_(keep, eliminate)]
    ek = matrix[np.ix_(eliminate, keep)]
    ee = matrix[np.ix_(eliminate, eliminate)]
    return kk - ke @ np.linalg.solve(ee, ek)


def direct_response(
    level: int, theta: float, z: float, commuting: bool, keep_vertices: list[int]
):
    """Direct response of H_m-zI, with z<0 so the matrix is positive definite."""
    h, _ = build_su2_bundle(level, theta, commuting=commuting)
    k = h - z * np.eye(h.shape[0], dtype=complex)
    vertices, _edges, _faces = sg_tree_graph_with_faces(level)
    return schur_reduce(k, keep_vertices, len(vertices))


def direct_interior_logdet(
    level: int, theta: float, z: float, commuting: bool, keep_vertices: list[int]
) -> float:
    """Log determinant of the principal block complementary to keep_vertices."""
    h, _ = build_su2_bundle(level, theta, commuting=commuting)
    k = h - z * np.eye(h.shape[0], dtype=complex)
    keep = vertex_dofs(keep_vertices)
    all_dofs = np.arange(h.shape[0])
    mask = np.ones(h.shape[0], dtype=bool)
    mask[keep] = False
    interior = all_dofs[mask]
    sign, value = np.linalg.slogdet(k[np.ix_(interior, interior)])
    if sign <= 0:
        raise AssertionError(f"interior Dirichlet block is not positive: sign={sign}")
    return float(value)


def positive_logdet(matrix: np.ndarray) -> float:
    sign, value = np.linalg.slogdet(matrix)
    if sign <= 0:
        raise AssertionError(f"expected positive determinant, got sign={sign}")
    return float(value)


def embed_response(
    target: np.ndarray, response: np.ndarray, node_map: list[int]
) -> None:
    """Add a child response into the corresponding parent skeleton slots."""
    for child_i, parent_i in enumerate(node_map):
        for child_j, parent_j in enumerate(node_map):
            target[
                2 * parent_i : 2 * parent_i + 2,
                2 * parent_j : 2 * parent_j + 2,
            ] += response[
                2 * child_i : 2 * child_i + 2,
                2 * child_j : 2 * child_j + 2,
            ]


def glue_block_logdet(skeleton: np.ndarray) -> float:
    """Log determinant of the six spin degrees at the three glue vertices."""
    glue = vertex_dofs([3, 4, 5])
    return positive_logdet(skeleton[np.ix_(glue, glue)])


def flipped_child_response(
    augmented: np.ndarray,
    level: int,
    theta: float,
    commuting: bool,
    maps: list[list[int]],
) -> np.ndarray:
    """Adjoint the unique c1-w_m flux edge in copy 2, then eliminate w_m."""
    vertices, _edges, faces = sg_tree_graph_with_faces(level)
    corners, w = boundary_data(vertices, level)
    _c0, c1, _c2 = corners

    assert w < c1
    assert maps[2][c1] < maps[2][w]

    r_m = (3**level - 1) // 2
    incident_flux_faces = [
        i for i, face in enumerate(faces) if set(face[:2]) == {w, c1}
    ]
    assert incident_flux_faces == [r_m], (level, incident_flux_faces, r_m)

    axis = 2 if commuting else r_m % 3
    assert commuting or axis == 1
    u = su2_rotation(axis, theta)

    # Copy 2 reverses the child index order:
    # Delta[w,c1]=U-U*, Delta[c1,w]=U*-U.
    result = augmented.copy()
    c1_slot, w_slot = 1, 3
    result[
        2 * w_slot : 2 * w_slot + 2,
        2 * c1_slot : 2 * c1_slot + 2,
    ] += u - u.conj().T
    result[
        2 * c1_slot : 2 * c1_slot + 2,
        2 * w_slot : 2 * w_slot + 2,
    ] += u.conj().T - u

    return schur_reduce(result, [0, 1, 2], 4)


def assemble_corner_response(
    response: np.ndarray, flipped_response: np.ndarray, z: float
):
    """Return the parent corner response and the glue-block log determinant."""
    skeleton = np.zeros((12, 12), dtype=complex)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton, response, [3, 1, 4])
    embed_response(skeleton, flipped_response, [5, 4, 2])

    for glue in (3, 4, 5):
        skeleton[
            2 * glue : 2 * glue + 2, 2 * glue : 2 * glue + 2
        ] += z * IDENTITY_2

    glue_logdet = glue_block_logdet(skeleton)
    return schur_reduce(skeleton, [0, 1, 2], 6), glue_logdet


def assemble_augmented_response(
    response: np.ndarray,
    augmented: np.ndarray,
    flipped_response: np.ndarray,
    z: float,
):
    """Return the augmented parent response and its glue-block log determinant."""
    skeleton = np.zeros((14, 14), dtype=complex)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton, augmented, [3, 1, 4, 6])
    embed_response(skeleton, flipped_response, [5, 4, 2])

    for glue in (3, 4, 5):
        skeleton[
            2 * glue : 2 * glue + 2, 2 * glue : 2 * glue + 2
        ] += z * IDENTITY_2

    glue_logdet = glue_block_logdet(skeleton)
    return schur_reduce(skeleton, [0, 1, 2, 6], 7), glue_logdet


def flip_from_boundary_state(
    augmented: np.ndarray, theta: float, commuting: bool
) -> np.ndarray:
    """Apply the same copy-2 edge adjoint using the all-level axis rule."""
    u = su2_rotation(2 if commuting else 1, theta)
    result = augmented.copy()
    result[6:8, 2:4] += u - u.conj().T
    result[2:4, 6:8] += u.conj().T - u
    return schur_reduce(result, [0, 1, 2], 4)


def limiting_logdet_density(
    theta: float, mu: float, commuting: bool, terms: int
) -> tuple[float, float]:
    """Evaluate the constant-size series for the normalized log determinant."""
    if mu < 0:
        raise ValueError("The mass parameter must be nonnegative.")
    lower = spectral_lower_bound(theta, mu)
    if lower <= 0:
        raise ValueError(
            "At zero mass this angle has no proved uniform gap; "
            "use a nonzero angle or positive mass."
        )
    vertices, _edges, _faces = sg_tree_graph_with_faces(1)
    corners, w = boundary_data(vertices, 1)
    response = direct_response(1, theta, -mu, commuting, corners)
    augmented = direct_response(1, theta, -mu, commuting, corners + [w])
    log_dirichlet = direct_interior_logdet(
        1, theta, -mu, commuting, corners
    )
    total = log_dirichlet / 9.0

    for level in range(1, terms + 1):
        flipped = flip_from_boundary_state(augmented, theta, commuting)
        response_next, glue_logdet = assemble_corner_response(
            response, flipped, -mu
        )
        augmented_next, _ = assemble_augmented_response(
            response, augmented, flipped, -mu
        )
        total += glue_logdet / (3.0 ** (level + 2))
        response, augmented = response_next, augmented_next

    c_mu = max(abs(math.log(lower)), math.log(8.0 + mu))
    tail_bound = c_mu / (3.0 ** (terms + 1))
    return total, tail_bound


def moment_truncation_k4_k8(theta: float, mu: float) -> tuple[float, float]:
    """Independent GFT moment expansion through k=8 plus its rigorous tail."""
    if mu <= 8:
        raise ValueError("The trace-moment series comparison requires mu>8.")
    s = math.sin(theta / 2.0)
    c = math.cos(theta / 2.0)
    limits = {
        4: -16.0 * s**2 / 9.0,
        5: -20.0 * s**2 * (16.0 - c) / 9.0,
        6: 16.0 * s**2 * (30.0 * c - 257.0) / 9.0,
        7: s**2 * (-130368.0 + 22260.0 * c + 56.0 * s) / 27.0,
        8: s**2 * (
            -1236736.0
            + 282240.0 * c
            - 2016.0 * c**2
            + s * (1792.0 - 192.0 * c)
        ) / 27.0,
    }
    partial = sum(
        ((-1.0) ** (k + 1)) * value / (k * mu**k)
        for k, value in limits.items()
    )
    q = 8.0 / mu
    tail = 2.0 * q**9 / (9.0 * (1.0 - q))
    return partial, tail


def check_case(theta: float, z: float, commuting: bool, max_level: int):
    if z > 0:
        raise ValueError("The spectral parameter z must be nonpositive.")
    if spectral_lower_bound(theta, -z) <= 0:
        raise ValueError("The selected angle and mass do not give a positive operator.")

    vertices, _edges, _faces = sg_tree_graph_with_faces(1)
    corners, w = boundary_data(vertices, 1)
    response = direct_response(1, theta, z, commuting, corners)
    augmented = direct_response(1, theta, z, commuting, corners + [w])

    log_dirichlet = direct_interior_logdet(1, theta, z, commuting, corners)
    log_augmented_dirichlet = direct_interior_logdet(
        1, theta, z, commuting, corners + [w]
    )

    max_corner_error = 0.0
    max_augmented_error = 0.0
    max_dirichlet_log_error = 0.0
    max_augmented_log_error = 0.0
    max_full_logdet_error = 0.0

    for level in range(1, max_level):
        maps = copy_maps(level)
        child_vertices, _ce, _cf = sg_tree_graph_with_faces(level)
        _child_corners, child_w = boundary_data(child_vertices, level)
        parent_vertices, _pe, _pf = sg_tree_graph_with_faces(level + 1)
        parent_corners, parent_w = boundary_data(parent_vertices, level + 1)
        assert maps[1][child_w] == parent_w

        flipped = flipped_child_response(
            augmented, level, theta, commuting, maps
        )
        response_next, glue_logdet = assemble_corner_response(
            response, flipped, z
        )
        augmented_next, augmented_glue_logdet = assemble_augmented_response(
            response, augmented, flipped, z
        )

        log_dirichlet_next = 3.0 * log_dirichlet + glue_logdet
        log_augmented_dirichlet_next = (
            2.0 * log_dirichlet
            + log_augmented_dirichlet
            + augmented_glue_logdet
        )

        direct_response_next = direct_response(
            level + 1, theta, z, commuting, parent_corners
        )
        direct_augmented_next = direct_response(
            level + 1, theta, z, commuting, parent_corners + [parent_w]
        )
        direct_log_dirichlet_next = direct_interior_logdet(
            level + 1, theta, z, commuting, parent_corners
        )
        direct_log_augmented_next = direct_interior_logdet(
            level + 1, theta, z, commuting, parent_corners + [parent_w]
        )

        err_corner = float(np.max(np.abs(response_next - direct_response_next)))
        err_augmented = float(
            np.max(np.abs(augmented_next - direct_augmented_next))
        )
        err_dirichlet = abs(log_dirichlet_next - direct_log_dirichlet_next)
        err_aug_dirichlet = abs(
            log_augmented_dirichlet_next - direct_log_augmented_next
        )

        h_parent, _ = build_su2_bundle(level + 1, theta, commuting=commuting)
        k_parent = h_parent - z * np.eye(h_parent.shape[0], dtype=complex)
        direct_full_logdet = positive_logdet(k_parent)
        recursive_full_logdet = (
            log_dirichlet_next + positive_logdet(response_next)
        )
        err_full_logdet = abs(recursive_full_logdet - direct_full_logdet)

        max_corner_error = max(max_corner_error, err_corner)
        max_augmented_error = max(max_augmented_error, err_augmented)
        max_dirichlet_log_error = max(max_dirichlet_log_error, err_dirichlet)
        max_augmented_log_error = max(max_augmented_log_error, err_aug_dirichlet)
        max_full_logdet_error = max(max_full_logdet_error, err_full_logdet)

        assert err_corner < RESPONSE_TOLERANCE, (
            theta, z, commuting, level, err_corner
        )
        assert err_augmented < RESPONSE_TOLERANCE, (
            theta, z, commuting, level, err_augmented
        )
        assert err_dirichlet < LOGDET_TOLERANCE, (
            theta, z, commuting, level, err_dirichlet
        )
        assert err_aug_dirichlet < LOGDET_TOLERANCE, (
            theta, z, commuting, level, err_aug_dirichlet
        )
        assert err_full_logdet < LOGDET_TOLERANCE, (
            theta, z, commuting, level, err_full_logdet
        )

        response = response_next
        augmented = augmented_next
        log_dirichlet = log_dirichlet_next
        log_augmented_dirichlet = log_augmented_dirichlet_next

    return (
        max_corner_error,
        max_augmented_error,
        max_dirichlet_log_error,
        max_augmented_log_error,
        max_full_logdet_error,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-level", type=int, default=4)
    parser.add_argument("--series-terms", type=int, default=30)
    args = parser.parse_args()
    if not 2 <= args.max_level <= 4:
        raise SystemExit("--max-level must be between 2 and 4")
    if not 1 <= args.series_terms <= 100:
        raise SystemExit("--series-terms must be between 1 and 100")

    for theta, z in CASES:
        values = {}
        for commuting in (False, True):
            errors = check_case(theta, z, commuting, args.max_level)
            density, tail = limiting_logdet_density(
                theta, -z, commuting, args.series_terms
            )
            values[commuting] = (density, tail)
            model = "commuting control" if commuting else "non-commuting SU(2)"
            print(
                f"theta={theta:.12g}, z={z:.12g}, {model}: "
                f"S={errors[0]:.3e}, Shat={errors[1]:.3e}, "
                f"logD={errors[2]:.3e}, logDhat={errors[3]:.3e}, "
                f"logdet={errors[4]:.3e}, density={density:.15g}, "
                f"tail<={tail:.3e}"
            )
        difference = values[False][0] - values[True][0]
        difference_tail = values[False][1] + values[True][1]
        print(
            f"  normalized logdet difference: {difference:.15g} "
            f"(analytic series tail <= {difference_tail:.3e}; "
            "floating-point roundoff is additional)"
        )
        if math.isclose(theta, math.pi / 2.0) and math.isclose(-z, 100.0):
            moment_partial, moment_tail = moment_truncation_k4_k8(theta, -z)
            crosscheck_bound = moment_tail + difference_tail + 1.0e-12
            discrepancy = abs(difference - moment_partial)
            print(
                f"  independent moment k=4..8: {moment_partial:.15g}; "
                f"discrepancy={discrepancy:.3e}; "
                f"moment tail<={moment_tail:.3e}; "
                f"combined bound+roundoff={crosscheck_bound:.3e}"
            )
            assert discrepancy <= crosscheck_bound, (
                theta, z, difference, moment_partial, crosscheck_bound
            )

    sweep = {}
    print("Massless angle sweep on one 4*pi SU(2) period:")
    for k in range(1, 24):
        theta = k * math.pi / 6.0
        nc, nc_tail = limiting_logdet_density(
            theta, 0.0, False, args.series_terms
        )
        control, control_tail = limiting_logdet_density(
            theta, 0.0, True, args.series_terms
        )
        difference = nc - control
        tail = nc_tail + control_tail
        sweep[k] = (difference, tail)
        print(
            f"  theta={k}/6*pi: F0={difference:.15g}, "
            f"series tail<={tail:.3e}"
        )
        if k == 12:
            assert abs(difference) <= tail + 1.0e-12, (
                "At theta=2*pi the two connections must coincide",
                difference, tail
            )

    reflection_errors = []
    for k in range(1, 12):
        left, left_tail = sweep[k]
        right, right_tail = sweep[24 - k]
        reflection_errors.append(
            (k, abs(left - right), left_tail + right_tail)
        )
    max_reflection = max((x[1] for x in reflection_errors), default=0.0)
    max_reflection_bound = max((x[2] for x in reflection_errors), default=0.0)
    print(
        "  theta -> 4*pi-theta reflection diagnostic: "
        f"max discrepancy={max_reflection:.3e}, "
        f"combined analytic tails<={max_reflection_bound:.3e} "
        "(floating-point roundoff is additional)"
    )

    min_nonzero = min(
        (value for k, (value, _tail) in sweep.items() if k != 12),
        default=float("nan")
    )
    max_value = max((value for value, _tail in sweep.values()), default=float("nan"))
    print(
        f"  sampled nonzero-angle range excluding theta=2*pi: "
        f"min={min_nonzero:.15g}, max={max_value:.15g}"
    )

    print("Small-angle massless diagnostic:")
    small_angle_values = []
    for theta in (0.2, 0.1, 0.05, 0.02, 0.01):
        nc, nc_tail = limiting_logdet_density(
            theta, 0.0, False, args.series_terms
        )
        control, control_tail = limiting_logdet_density(
            theta, 0.0, True, args.series_terms
        )
        difference = nc - control
        tail = nc_tail + control_tail
        small_angle_values.append((theta, difference, tail))
        print(
            f"  theta={theta:.8g}: F0={difference:.15g}, "
            f"series tail<={tail:.3e}"
        )

    spectral_dimension = math.log(9.0) / math.log(5.0)
    print(
        f"Self-similar small-angle scaling diagnostic, d_s={spectral_dimension:.12g}:"
    )
    scaling_values = []
    for start_angle in (0.2, 0.1):
        print(f"  phase start theta_0={start_angle:.8g}:")
        phase_values = []
        for j in range(7):
            theta = start_angle * 5.0 ** (-0.5 * j)
            nc, nc_tail = limiting_logdet_density(
                theta, 0.0, False, args.series_terms
            )
            control, control_tail = limiting_logdet_density(
                theta, 0.0, True, args.series_terms
            )
            difference = nc - control
            tail = nc_tail + control_tail
            scaled = difference / (theta ** spectral_dimension)
            phase_values.append((theta, difference, scaled, tail))
            scaling_values.append((theta, difference, scaled, tail))
            print(
                f"    j={j}, theta={theta:.12g}: F0={difference:.15g}, "
                f"F0/theta^d_s={scaled:.15g}, tail<={tail:.3e}"
            )

    print(
        "Boundary-response, Dirichlet-determinant, normalized logdet-density, "
        f"4*pi angle sweep, and small-angle diagnostics checked through level {args.max_level}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
