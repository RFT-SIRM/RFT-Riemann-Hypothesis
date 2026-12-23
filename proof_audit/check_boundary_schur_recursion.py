#!/usr/bin/env python3
"""Check the exact boundary Schur recursion for the pinned SU(2)-gasket operator.

The graph and connection matrices are imported from the immutable
Evgeny-Theorem revision pinned in BOUNDARY_SCHUR_RECURSION.md.
The test compares the 6x6 and 8x8 recursive responses with direct Schur
complements of the full parent matrices. It is a floating-point regression
check of the written block-algebra derivation, not a formal proof.
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(
    os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem")
)
sys.path.insert(0, str(UPSTREAM / "src"))

from graph.sg_graph import sg_tree_graph_with_faces  # noqa: E402
from operators.operators import build_su2_bundle  # noqa: E402
from su2.su2_utils import su2_rotation  # noqa: E402

IDENTITY_2 = np.eye(2, dtype=complex)
OFFSETS = ((0.0, 0.0), (0.5, 0.0), (0.0, 0.5))
CASES = ((0.7, -1.37), (2.0, -0.7), (math.pi, -4.0))
TOLERANCE = 2.0e-10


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


def flipped_child_response(
    augmented: np.ndarray,
    level: int,
    theta: float,
    z: float,
    commuting: bool,
    maps: list[list[int]],
) -> np.ndarray:
    """Adjoint the unique c1-w_m flux edge in copy 2, then eliminate w_m."""
    vertices, _edges, faces = sg_tree_graph_with_faces(level)
    corners, w = boundary_data(vertices, level)
    c0, c1, c2 = corners

    # In the child, w_m precedes c1 in vertex order; in copy 2 the order reverses.
    assert w < c1
    assert maps[2][c1] < maps[2][w]

    r_m = (3**level - 1) // 2
    incident_flux_faces = [
        i for i, face in enumerate(faces) if set(face[:2]) == {w, c1}
    ]
    assert incident_flux_faces == [r_m], (level, incident_flux_faces, r_m)

    # r_m == 1 mod 3, so the actual model uses the y-axis; the commuting
    # control uses z on every face.
    axis = 2 if commuting else r_m % 3
    assert commuting or axis == 1
    u = su2_rotation(axis, theta)

    # The child has K[w,c1]=-U and K[c1,w]=-U*. Copy 2 reverses the
    # index order, so in child coordinates their changes are:
    # Delta[w,c1]=U-U*, Delta[c1,w]=U*-U.
    result = augmented.copy()
    c1_slot, w_slot = 1, 3  # boundary order is [c0,c1,c2,w]
    result[
        2 * w_slot : 2 * w_slot + 2,
        2 * c1_slot : 2 * c1_slot + 2,
    ] += u - u.conj().T
    result[
        2 * c1_slot : 2 * c1_slot + 2,
        2 * w_slot : 2 * w_slot + 2,
    ] += u.conj().T - u

    # Eliminate only the retained auxiliary vertex w_m.
    return schur_reduce(result, [0, 1, 2], 4)


def assemble_corner_response(
    response: np.ndarray, flipped_response: np.ndarray, z: float
) -> np.ndarray:
    """Build the parent six-corner skeleton and eliminate its three glues."""
    # Parent slots: [p0,p1,p2,g01,g12,g20].
    skeleton = np.zeros((12, 12), dtype=complex)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton, response, [3, 1, 4])
    embed_response(skeleton, flipped_response, [5, 4, 2])

    # Every glue vertex occurs in two child K=H-zI matrices, but once in
    # the parent. Correct the double-counted -zI by adding +zI there.
    for glue in (3, 4, 5):
        skeleton[
            2 * glue : 2 * glue + 2, 2 * glue : 2 * glue + 2
        ] += z * IDENTITY_2

    return schur_reduce(skeleton, [0, 1, 2], 6)


def assemble_augmented_response(
    response: np.ndarray,
    augmented: np.ndarray,
    flipped_response: np.ndarray,
    z: float,
) -> np.ndarray:
    """Build the parent skeleton retaining its outer corners and w_{m+1}."""
    # Parent slots: [p0,p1,p2,g01,g12,g20,w_parent].
    skeleton = np.zeros((14, 14), dtype=complex)
    embed_response(skeleton, response, [0, 3, 5])
    # w_{m+1}=phi_1(w_m), so copy 1 must retain the fourth child boundary node.
    embed_response(skeleton, augmented, [3, 1, 4, 6])
    embed_response(skeleton, flipped_response, [5, 4, 2])

    for glue in (3, 4, 5):
        skeleton[
            2 * glue : 2 * glue + 2, 2 * glue : 2 * glue + 2
        ] += z * IDENTITY_2

    return schur_reduce(skeleton, [0, 1, 2, 6], 7)


def check_case(theta: float, z: float, commuting: bool, max_level: int):
    if z >= 0:
        raise ValueError("The spectral parameter z must be negative.")
    vertices, _edges, _faces = sg_tree_graph_with_faces(1)
    corners, w = boundary_data(vertices, 1)

    response = direct_response(1, theta, z, commuting, corners)
    augmented = direct_response(1, theta, z, commuting, corners + [w])
    maximum_corner_error = 0.0
    maximum_augmented_error = 0.0

    for level in range(1, max_level):
        maps = copy_maps(level)
        child_vertices, _ce, _cf = sg_tree_graph_with_faces(level)
        _child_corners, child_w = boundary_data(child_vertices, level)
        parent_vertices, _pe, _pf = sg_tree_graph_with_faces(level + 1)
        _parent_corners, parent_w = boundary_data(parent_vertices, level + 1)
        assert maps[1][child_w] == parent_w

        flipped = flipped_child_response(
            augmented, level, theta, z, commuting, maps
        )
        predicted = assemble_corner_response(response, flipped, z)
        predicted_augmented = assemble_augmented_response(
            response, augmented, flipped, z
        )

        parent_corners, _ = boundary_data(parent_vertices, level + 1)
        direct = direct_response(
            level + 1, theta, z, commuting, parent_corners
        )
        direct_augmented = direct_response(
            level + 1,
            theta,
            z,
            commuting,
            parent_corners + [parent_w],
        )

        err = float(np.max(np.abs(predicted - direct)))
        augmented_err = float(
            np.max(np.abs(predicted_augmented - direct_augmented))
        )
        maximum_corner_error = max(maximum_corner_error, err)
        maximum_augmented_error = max(maximum_augmented_error, augmented_err)
        assert err < TOLERANCE, (theta, z, commuting, level, err)
        assert augmented_err < TOLERANCE, (
            theta,
            z,
            commuting,
            level,
            augmented_err,
        )

        response = predicted
        augmented = predicted_augmented

    return maximum_corner_error, maximum_augmented_error


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-level", type=int, default=4)
    args = parser.parse_args()
    if not 2 <= args.max_level <= 4:
        raise SystemExit("--max-level must be between 2 and 4")

    for theta, z in CASES:
        for commuting in (False, True):
            corner_error, augmented_error = check_case(
                theta, z, commuting, args.max_level
            )
            model = "commuting control" if commuting else "non-commuting SU(2)"
            print(
                f"theta={theta:.12g}, z={z:.12g}, {model}: "
                f"corner max error={corner_error:.3e}, "
                f"augmented max error={augmented_error:.3e}"
            )

    print(
        "Boundary Schur recursion agrees with direct parent responses "
        f"through level {args.max_level} (tolerance {TOLERANCE:.1e})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
