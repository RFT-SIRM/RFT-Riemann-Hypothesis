#!/usr/bin/env python3
"""Exact verification of the Q8 and C4 voltage covers of the pinned SG graphs.

The labels are the exact quaternion units corresponding to the source SU(2) matrices
at theta = pi. The script checks the face partition, cycle holonomies, generated deck
groups, and connectedness of the derived covers for levels 1..max_level.

This is a finite-graph certificate. It does not compute a zeta function or prove RH.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
GRAPH_SOURCE = UPSTREAM / "src" / "graph" / "sg_graph.py"

Quaternion = tuple[int, int, int, int]
ONE: Quaternion = (1, 0, 0, 0)
NEG_ONE: Quaternion = (-1, 0, 0, 0)
GX: Quaternion = (0, 1, 0, 0)
GY: Quaternion = (0, 0, 1, 0)
GZ: Quaternion = (0, 0, 0, 1)
AXES = (GX, GY, GZ)
Q8 = {
    ONE, NEG_ONE,
    GX, (0, -1, 0, 0),
    GY, (0, 0, -1, 0),
    GZ, (0, 0, 0, -1),
}


def multiply(left: Quaternion, right: Quaternion) -> Quaternion:
    """Hamilton product in the basis (1, i, j, k)."""
    a, b, c, d = left
    e, f, g, h = right
    return (
        a * e - b * f - c * g - d * h,
        a * f + b * e + c * h - d * g,
        a * g - b * h + c * e + d * f,
        a * h + b * g - c * f + d * e,
    )


def inverse(value: Quaternion) -> Quaternion:
    a, b, c, d = value
    return (a, -b, -c, -d)


def generated_subgroup(generators: list[Quaternion]) -> set[Quaternion]:
    steps = [item for generator in generators for item in (generator, inverse(generator))]
    subgroup = {ONE}
    queue = deque([ONE])
    while queue:
        current = queue.popleft()
        for generator in steps:
            product = multiply(current, generator)
            if product not in subgroup:
                subgroup.add(product)
                queue.append(product)
    return subgroup


def load_graph_builder():
    if not GRAPH_SOURCE.is_file():
        raise FileNotFoundError(
            f"pinned graph source not found: {GRAPH_SOURCE}; set ET_PATH"
        )
    spec = importlib.util.spec_from_file_location("pinned_sg_graph", GRAPH_SOURCE)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load graph source: {GRAPH_SOURCE}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.sg_tree_graph_with_faces


def directed_voltage(
    labels: dict[tuple[int, int], Quaternion], source: int, target: int
) -> Quaternion:
    if source < target:
        return labels.get((source, target), ONE)
    return inverse(labels.get((target, source), ONE))


def cover_is_connected(
    vertex_count: int,
    edges: set[tuple[int, int]],
    labels: dict[tuple[int, int], Quaternion],
    deck_group: set[Quaternion],
) -> bool:
    adjacency: dict[tuple[int, Quaternion], list[tuple[int, Quaternion]]] = {
        (vertex, sheet): [] for vertex in range(vertex_count) for sheet in deck_group
    }
    for source, target in edges:
        voltage = labels.get((source, target), ONE)
        for sheet in deck_group:
            endpoint_sheet = multiply(sheet, voltage)
            adjacency[(source, sheet)].append((target, endpoint_sheet))
            adjacency[(target, endpoint_sheet)].append((source, sheet))

    start = (0, ONE)
    visited = {start}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for neighbour in adjacency[current]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return len(visited) == vertex_count * len(deck_group)


def check_level(level: int, graph_builder) -> tuple[int, int, int, int, int]:
    vertices, source_edges, faces = graph_builder(level)
    edges = {tuple(sorted(edge)) for edge in source_edges}
    assert len(vertices) == (3 ** (level + 1) + 3) // 2
    assert len(edges) == 3 ** (level + 1)
    assert len(faces) == 3 ** level

    face_edge_union: set[tuple[int, int]] = set()
    nc_labels: dict[tuple[int, int], Quaternion] = {}
    control_labels: dict[tuple[int, int], Quaternion] = {}
    nc_holonomies: list[Quaternion] = []
    control_holonomies: list[Quaternion] = []

    for index, (a, b, c) in enumerate(faces):
        triangle_edges = {
            tuple(sorted((a, b))),
            tuple(sorted((b, c))),
            tuple(sorted((c, a))),
        }
        assert len(triangle_edges) == 3
        assert face_edge_union.isdisjoint(triangle_edges)
        face_edge_union.update(triangle_edges)

        flux_edge = tuple(sorted((a, b)))
        axis = AXES[index % 3]
        assert flux_edge not in nc_labels
        nc_labels[flux_edge] = axis
        control_labels[flux_edge] = GZ

        nc_holonomy = multiply(
            multiply(
                directed_voltage(nc_labels, a, b),
                directed_voltage(nc_labels, b, c),
            ),
            directed_voltage(nc_labels, c, a),
        )
        control_holonomy = multiply(
            multiply(
                directed_voltage(control_labels, a, b),
                directed_voltage(control_labels, b, c),
            ),
            directed_voltage(control_labels, c, a),
        )
        assert nc_holonomy in (axis, inverse(axis))
        assert control_holonomy in (GZ, inverse(GZ))
        nc_holonomies.append(nc_holonomy)
        control_holonomies.append(control_holonomy)

    assert face_edge_union == edges
    assert {vertex for face in faces for vertex in face} == set(range(len(vertices)))
    assert generated_subgroup(nc_holonomies) == Q8
    control_group = generated_subgroup(control_holonomies)
    assert control_group == generated_subgroup([GZ])
    assert len(control_group) == 4

    assert cover_is_connected(len(vertices), edges, nc_labels, Q8)
    assert cover_is_connected(len(vertices), edges, control_labels, control_group)
    return len(vertices), len(edges), len(faces), len(Q8), len(control_group)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-level", type=int, default=4)
    args = parser.parse_args()
    if not 1 <= args.max_level <= 4:
        raise SystemExit("--max-level must be between 1 and 4")

    assert multiply(GX, GX) == NEG_ONE
    assert multiply(GY, GY) == NEG_ONE
    assert multiply(GZ, GZ) == NEG_ONE
    assert multiply(GX, GY) == GZ
    assert multiply(GY, GX) == inverse(GZ)
    graph_builder = load_graph_builder()

    for level in range(1, args.max_level + 1):
        nv, ne, nf, nc_order, control_order = check_level(level, graph_builder)
        print(
            f"m={level}: V={nv}, E={ne}, faces={nf}; "
            f"non-commuting deck group Q8 (order {nc_order}), "
            f"control deck group C4 (order {control_order}); both covers connected",
            flush=True,
        )
    print("PASS: exact Q8/C4 voltage-cover checks")


if __name__ == "__main__":
    main()
