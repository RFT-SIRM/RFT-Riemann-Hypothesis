#!/usr/bin/env python3
"""Exact ARITHION cross-check of the pinned SU(2) boundary Schur recursion.

This is a finite exact regression for levels 1 -> 2, not a universal theorem.
The graph and face traversal come from the pinned Evgeny-Theorem source; all
operator entries, SU(2) links, inverses, and Schur complements are constructed
and evaluated over Q(i) with ARITHION v0.2.1.
"""

from __future__ import annotations

from fractions import Fraction
from hashlib import sha256
from importlib.metadata import PackageNotFoundError, version
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
ARITHION_VERSION = "0.2.1"
ARITHION_REVISION = "57f6454d4caecd32f795beae703561c881d8bdf8"
UPSTREAM_REVISION = "f3f0442c2070d938d72a7487260d1a50784ab687"
COS_HALF = Fraction(3, 5)
SIN_HALF = Fraction(4, 5)
SPECTRAL_PARAMETER = Fraction(-1)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def checked_revision(path: Path, expected: str, label: str) -> None:
    try:
        result = subprocess.run(
            ["git", "-C", str(path), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
        )
    except (OSError, subprocess.CalledProcessError) as exc:
        raise AssertionError(f"cannot identify pinned {label} revision: {exc}") from exc
    actual = result.stdout.strip()
    require(actual == expected, f"{label} revision mismatch: {actual} != {expected}")


def exact_rotation(axis: int):
    """exp(-i theta/2 sigma_axis) at cos=3/5, sin=4/5, over Q(i)."""
    from arithion.domains.gaussian import GaussianRational as G
    from arithion.domains.matrix import Matrix
    from arithion.gauge import SU2Element

    c, s = G(COS_HALF), G(SIN_HALF)
    zero = G(0)
    if axis == 0:
        rows = ((c, G(0, -SIN_HALF)), (G(0, -SIN_HALF), c))
    elif axis == 1:
        rows = ((c, -s), (s, c))
    elif axis == 2:
        rows = ((G(COS_HALF, -SIN_HALF), zero), (zero, G(COS_HALF, SIN_HALF)))
    else:
        raise ValueError(f"invalid Pauli axis: {axis}")
    return SU2Element(Matrix(rows))


def permuted_schur(matrix, node_count: int, keep_nodes: tuple[int, ...]):
    """Schur-reduce a 2x2 spin-block matrix, retaining nodes in caller order."""
    from arithion.domains.matrix import Matrix
    from arithion.operators import schur_complement

    dimension = 2 * node_count
    require(matrix.shape == (dimension, dimension), "operator/node dimension mismatch")
    require(len(set(keep_nodes)) == len(keep_nodes), "retained nodes must be unique")
    require(all(0 <= node < node_count for node in keep_nodes), "retained node out of range")

    keep_dofs = [2 * node + spin for node in keep_nodes for spin in range(2)]
    keep_set = set(keep_dofs)
    permutation = keep_dofs + [index for index in range(dimension) if index not in keep_set]
    reordered = Matrix([
        [matrix.data[permutation[i]][permutation[j]] for j in range(dimension)]
        for i in range(dimension)
    ])
    result = schur_complement(reordered, range(len(keep_dofs), dimension))
    return result.matrix


def graph_and_operator(level: int, commuting: bool):
    """Build the pinned graph connection Laplacian plus the exact mass shift."""
    from arithion.domains.gaussian import GaussianRational as G
    from arithion.domains.matrix import Matrix
    from arithion.gauge import GaugeConnection, SU2Element
    from arithion.geometry import FiniteGraph
    from graph.sg_graph import expected_counts, sg_tree_graph_with_faces

    vertices, edges, faces = sg_tree_graph_with_faces(level)
    require(
        (len(vertices), len(edges), len(faces)) == expected_counts(level),
        f"pinned graph counts failed at level {level}",
    )

    labels = tuple(f"v{index:04d}" for index in range(len(vertices)))
    index_of = {label: index for index, label in enumerate(labels)}
    graph = FiniteGraph(
        labels,
        tuple((labels[left], labels[right]) for left, right in edges),
    )
    require(len(graph.edges) == len(edges), f"duplicate edge in level {level}")

    flux_axes: dict[tuple[int, int], int] = {}
    for face_index, (left, right, _third) in enumerate(faces):
        edge = tuple(sorted((left, right)))
        require(edge not in flux_axes, "a flux edge was assigned more than once")
        flux_axes[edge] = 2 if commuting else face_index % 3
    require(len(flux_axes) == len(faces), "not every face contributes one flux edge")

    identity = SU2Element.identity()
    links = {}
    for left_label, right_label in graph.edges:
        left, right = index_of[left_label], index_of[right_label]
        axis = flux_axes.get((left, right))
        links[(left_label, right_label)] = identity if axis is None else exact_rotation(axis)
    connection = GaugeConnection(graph, links)

    # Check the exact connection law on one face, including gauge covariance.
    first_face = faces[0]
    loop = tuple(labels[index] for index in first_face) + (labels[first_face[0]],)
    gauges = {
        label: exact_rotation(index % 3)
        for index, label in enumerate(graph.vertices)
    }
    require(
        connection.holonomy_is_gauge_covariant(loop, gauges),
        f"exact gauge-covariance check failed at level {level}",
    )

    # K_m(z) = H_m - z I, with z=-1.  The positive shift makes every
    # principal block invertible; no floating-point operation is used.
    dimension = 2 * len(vertices)
    zero = G(0)
    values = [[zero for _ in range(dimension)] for _ in range(dimension)]
    shift = -SPECTRAL_PARAMETER
    for label in graph.vertices:
        vertex = index_of[label]
        diagonal = G(graph.degree(label) + shift)
        values[2 * vertex][2 * vertex] = diagonal
        values[2 * vertex + 1][2 * vertex + 1] = diagonal

    for left_label, right_label in graph.edges:
        left, right = index_of[left_label], index_of[right_label]
        link = connection.transport(left_label, right_label).matrix
        reverse = link.conjugate_transpose()
        for row in range(2):
            for column in range(2):
                values[2 * left + row][2 * right + column] = -link.data[row][column]
                values[2 * right + row][2 * left + column] = -reverse.data[row][column]

    operator = Matrix(values)
    require(
        operator.conjugate_transpose() == operator,
        f"operator is not exactly Hermitian at level {level}",
    )
    return vertices, operator


def boundary_nodes(vertices, level: int) -> tuple[int, int, int, int]:
    lookup = {point: index for index, point in enumerate(vertices)}
    corners = (
        lookup[(0.0, 0.0)],
        lookup[(1.0, 0.0)],
        lookup[(0.0, 1.0)],
    )
    w = lookup[(round(1.0 - 2.0 ** (-level), 10), 0.0)]
    return corners[0], corners[1], corners[2], w


def direct_responses(level: int, commuting: bool):
    vertices, operator = graph_and_operator(level, commuting)
    c0, c1, c2, w = boundary_nodes(vertices, level)
    corner = permuted_schur(operator, len(vertices), (c0, c1, c2))
    augmented = permuted_schur(operator, len(vertices), (c0, c1, c2, w))
    return corner, augmented


def embed(target: list[list], response, node_map: tuple[int, ...]) -> None:
    from arithion.domains.gaussian import GaussianRational as G

    require(response.shape == (2 * len(node_map), 2 * len(node_map)),
            "child response has the wrong block dimension")
    for child_row, parent_row in enumerate(node_map):
        for child_column, parent_column in enumerate(node_map):
            for spin_row in range(2):
                for spin_column in range(2):
                    i = 2 * parent_row + spin_row
                    j = 2 * parent_column + spin_column
                    target[i][j] = (
                        target[i][j]
                        + response.data[2 * child_row + spin_row][2 * child_column + spin_column]
                    )


def flip_child_response(augmented, commuting: bool):
    """Apply the unique copy-2 orientation reversal before eliminating w_m."""
    from arithion.domains.matrix import Matrix

    edge_axis = 2 if commuting else 1
    link = exact_rotation(edge_axis).matrix
    reverse = link.conjugate_transpose()
    values = [list(row) for row in augmented.data]

    # Augmented node order is [c0, c1, c2, w_m].
    for row in range(2):
        for column in range(2):
            values[6 + row][2 + column] += link.data[row][column] - reverse.data[row][column]
            values[2 + row][6 + column] += reverse.data[row][column] - link.data[row][column]

    return permuted_schur(Matrix(values), 4, (0, 1, 2))


def recursive_parent_responses(corner, augmented, commuting: bool):
    """One exact three-copy update for (S_m, S_hat_m) -> (S_{m+1}, S_hat_{m+1})."""
    from arithion.domains.gaussian import GaussianRational as G
    from arithion.domains.matrix import Matrix

    flipped = flip_child_response(augmented, commuting)
    zero = G(0)
    z = G(SPECTRAL_PARAMETER)

    # Six-node skeleton [p0, p1, p2, g01, g12, g20].
    skeleton = [[zero for _ in range(12)] for _ in range(12)]
    embed(skeleton, corner, (0, 3, 5))
    embed(skeleton, corner, (3, 1, 4))
    embed(skeleton, flipped, (5, 4, 2))
    for glue in (3, 4, 5):
        skeleton[2 * glue][2 * glue] += z
        skeleton[2 * glue + 1][2 * glue + 1] += z
    next_corner = permuted_schur(Matrix(skeleton), 6, (0, 1, 2))

    # Seven-node skeleton also retains w_{m+1} through copy 1.
    augmented_skeleton = [[zero for _ in range(14)] for _ in range(14)]
    embed(augmented_skeleton, corner, (0, 3, 5))
    embed(augmented_skeleton, augmented, (3, 1, 4, 6))
    embed(augmented_skeleton, flipped, (5, 4, 2))
    for glue in (3, 4, 5):
        augmented_skeleton[2 * glue][2 * glue] += z
        augmented_skeleton[2 * glue + 1][2 * glue + 1] += z
    next_augmented = permuted_schur(Matrix(augmented_skeleton), 7, (0, 1, 2, 6))
    return next_corner, next_augmented


def digest(matrix) -> str:
    payload = "\n".join(
        ";".join(
            f"{value.real.numerator}/{value.real.denominator},"
            f"{value.imag.numerator}/{value.imag.denominator}"
            for value in row
        )
        for row in matrix.data
    )
    return sha256(payload.encode("ascii")).hexdigest()


def run_case(commuting: bool) -> None:
    corner_1, augmented_1 = direct_responses(1, commuting)
    recursive_corner_2, recursive_augmented_2 = recursive_parent_responses(
        corner_1, augmented_1, commuting
    )
    direct_corner_2, direct_augmented_2 = direct_responses(2, commuting)

    label = "commuting-control" if commuting else "noncommuting"
    require(
        recursive_corner_2 == direct_corner_2,
        f"{label}: exact 6x6 corner response differs at level 2",
    )
    require(
        recursive_augmented_2 == direct_augmented_2,
        f"{label}: exact 8x8 augmented response differs at level 2",
    )
    print(f"{label}: exact 6x6 corner response PASS sha256={digest(direct_corner_2)}")
    print(f"{label}: exact 8x8 augmented response PASS sha256={digest(direct_augmented_2)}")


def main() -> int:
    try:
        installed_version = version("arithion-core")
    except PackageNotFoundError as exc:
        raise SystemExit("ARITHION is not installed in this verification environment") from exc
    require(installed_version == ARITHION_VERSION,
            f"expected ARITHION {ARITHION_VERSION}, found {installed_version}")
    checked_revision(UPSTREAM, UPSTREAM_REVISION, "Evgeny-Theorem")
    sys.path.insert(0, str(UPSTREAM / "src"))

    # The two non-commuting Pauli axes must remain genuinely non-commuting
    # at the exact rational point used in this finite regression.
    x_axis, y_axis = exact_rotation(0), exact_rotation(1)
    require(
        x_axis.matrix @ y_axis.matrix != y_axis.matrix @ x_axis.matrix,
        "exact x/y SU(2) rotations unexpectedly commute",
    )

    print(f"ARITHION_VERSION={installed_version}")
    print(f"ARITHION_REVISION={ARITHION_REVISION}")
    print(f"GRAPH_SOURCE_REVISION={UPSTREAM_REVISION}")
    print(f"EXACT_POINT=cos(theta/2):{COS_HALF};sin(theta/2):{SIN_HALF}")
    print(f"SPECTRAL_PARAMETER={SPECTRAL_PARAMETER}")
    run_case(commuting=False)
    run_case(commuting=True)
    print("ARITHION_EXACT_SCHUR_RECURSION=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
