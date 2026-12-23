#!/usr/bin/env python3
"""High-precision small-angle evaluation of the boundary Schur determinant series.

Uses mpmath arithmetic for the constant-size boundary state. The only
upstream input is the pinned finite Sierpinski graph at level 1, imported from
Evgeny-Theorem. This extends the double-precision regression by following two
self-similar angle phases to much smaller angles.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(os.environ.get("ET_PATH", ROOT / "external" / "Evgeny-Theorem"))
sys.path.insert(0, str(UPSTREAM / "src"))
from graph.sg_graph import sg_tree_graph_with_faces  # noqa: E402

mp.mp.dps = 90
TERMS = 55
I = mp.j
I2 = mp.eye(2)
PAULI = (
    mp.matrix([[0, 1], [1, 0]]),
    mp.matrix([[0, -I], [I, 0]]),
    mp.matrix([[1, 0], [0, -1]]),
)


def dagger(a: mp.matrix) -> mp.matrix:
    result = mp.matrix(a.cols, a.rows)
    for i in range(a.cols):
        for j in range(a.rows):
            result[i, j] = mp.conj(a[j, i])
    return result


def rotation(axis: int, theta: mp.mpf) -> mp.matrix:
    c = mp.cos(theta / 2)
    s = mp.sin(theta / 2)
    return c * I2 - I * s * PAULI[axis]


def add_block(target: mp.matrix, row_vertex: int, col_vertex: int, block: mp.matrix):
    for i in range(2):
        for j in range(2):
            target[2 * row_vertex + i, 2 * col_vertex + j] += block[i, j]


def vertex_dofs(vertices: list[int]) -> list[int]:
    return [dof for vertex in vertices for dof in (2 * vertex, 2 * vertex + 1)]


def principal(matrix: mp.matrix, indices: list[int]) -> mp.matrix:
    result = mp.matrix(len(indices), len(indices))
    for i, source_i in enumerate(indices):
        for j, source_j in enumerate(indices):
            result[i, j] = matrix[source_i, source_j]
    return result


def rectangular(matrix: mp.matrix, rows: list[int], cols: list[int]) -> mp.matrix:
    result = mp.matrix(len(rows), len(cols))
    for i, source_i in enumerate(rows):
        for j, source_j in enumerate(cols):
            result[i, j] = matrix[source_i, source_j]
    return result


def schur_reduce(
    matrix: mp.matrix, keep_vertices: list[int], vertex_count: int
) -> mp.matrix:
    keep = vertex_dofs(keep_vertices)
    all_dofs = list(range(2 * vertex_count))
    eliminate = [d for d in all_dofs if d not in set(keep)]
    kk = principal(matrix, keep)
    ke = rectangular(matrix, keep, eliminate)
    ek = rectangular(matrix, eliminate, keep)
    ee = principal(matrix, eliminate)

    solved = mp.matrix(len(eliminate), len(keep))
    for j in range(len(keep)):
        column = mp.matrix([ek[i, j] for i in range(len(eliminate))])
        solution = mp.lu_solve(ee, column)
        for i in range(len(eliminate)):
            solved[i, j] = solution[i]
    return kk - ke * solved


def positive_logdet(matrix: mp.matrix) -> mp.mpf:
    determinant = mp.det(matrix)
    value = mp.re(determinant)
    if value <= 0:
        raise ArithmeticError(f"expected positive determinant, got {mp.nstr(determinant, 12)}")
    return mp.log(value)


def build_level_one_h(theta: mp.mpf, commuting: bool) -> tuple[mp.matrix, list[tuple[float, float]]]:
    vertices, edges, faces = sg_tree_graph_with_faces(1)
    n = len(vertices)
    degree = [0] * n
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1

    flux = {tuple(sorted(e)): I2 for e in edges}
    for index, (a, b, _c) in enumerate(faces):
        axis = 2 if commuting else index % 3
        flux[tuple(sorted((a, b)))] = rotation(axis, theta)

    h = mp.matrix(2 * n, 2 * n)
    for vertex, deg in enumerate(degree):
        for spin in range(2):
            h[2 * vertex + spin, 2 * vertex + spin] = deg

    for u, v in edges:
        a, b = sorted((u, v))
        transport = flux[(a, b)]
        add_block(h, a, b, -transport)
        add_block(h, b, a, -dagger(transport))
    return h, vertices


def initial_state(theta: mp.mpf, commuting: bool):
    h, vertices = build_level_one_h(theta, commuting)
    lookup = {point: index for index, point in enumerate(vertices)}
    corners = [
        lookup[(0.0, 0.0)],
        lookup[(1.0, 0.0)],
        lookup[(0.0, 1.0)],
    ]
    w = lookup[(0.5, 0.0)]
    response = schur_reduce(h, corners, len(vertices))
    augmented = schur_reduce(h, corners + [w], len(vertices))

    keep = set(vertex_dofs(corners))
    interior = [i for i in range(h.rows) if i not in keep]
    d1 = positive_logdet(principal(h, interior))
    return response, augmented, d1


def embed_response(target: mp.matrix, response: mp.matrix, node_map: list[int]):
    for i, parent_i in enumerate(node_map):
        for j, parent_j in enumerate(node_map):
            for a in range(2):
                for b in range(2):
                    target[2 * parent_i + a, 2 * parent_j + b] += (
                        response[2 * i + a, 2 * j + b]
                    )


def glue_logdet(skeleton: mp.matrix) -> mp.mpf:
    glue = vertex_dofs([3, 4, 5])
    return positive_logdet(principal(skeleton, glue))


def flipped_child_response(augmented: mp.matrix, theta: mp.mpf, commuting: bool):
    u = rotation(2 if commuting else 1, theta)
    result = mp.matrix(augmented)
    add_block(result, 3, 1, u - dagger(u))
    add_block(result, 1, 3, dagger(u) - u)
    return schur_reduce(result, [0, 1, 2], 4)


def assemble_corner(response: mp.matrix, flipped: mp.matrix):
    skeleton = mp.matrix(12, 12)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton, response, [3, 1, 4])
    embed_response(skeleton, flipped, [5, 4, 2])
    g_logdet = glue_logdet(skeleton)
    return schur_reduce(skeleton, [0, 1, 2], 6), g_logdet


def assemble_augmented(
    response: mp.matrix, augmented: mp.matrix, flipped: mp.matrix
):
    skeleton = mp.matrix(14, 14)
    embed_response(skeleton, response, [0, 3, 5])
    embed_response(skeleton, augmented, [3, 1, 4, 6])
    embed_response(skeleton, flipped, [5, 4, 2])
    g_logdet = glue_logdet(skeleton)
    return schur_reduce(skeleton, [0, 1, 2, 6], 7), g_logdet


def face_gap(theta: mp.mpf) -> mp.mpf:
    delta = mp.acos(mp.cos(theta / 2))
    return 2 - 2 * mp.cos(delta / 3)


def determinant_density(theta: mp.mpf, commuting: bool):
    response, augmented, d1 = initial_state(theta, commuting)
    total = d1 / 9
    for level in range(1, TERMS + 1):
        flipped = flipped_child_response(augmented, theta, commuting)
        response_next, g_logdet = assemble_corner(response, flipped)
        augmented_next, _ = assemble_augmented(response, augmented, flipped)
        total += g_logdet / mp.mpf(3) ** (level + 2)
        response, augmented = response_next, augmented_next

    lower = face_gap(theta)
    c_theta = max(abs(mp.log(lower)), mp.log(8))
    tail = c_theta / (mp.mpf(3) ** (TERMS + 1))
    return total, tail


def main():
    ds = mp.log(9) / mp.log(5)
    print("High-precision massless small-angle scaling")
    print(f"precision={mp.mp.dps} decimal digits, terms={TERMS}, d_s={mp.nstr(ds, 20)}")

    reference = {
        mp.mpf("0.2"): mp.mpf("0.000866171144241701"),
        mp.mpf("0.1"): mp.mpf("0.000359918660593372"),
    }

    for start in (mp.mpf("0.2"), mp.mpf("0.1")):
        print(f"phase start={mp.nstr(start, 8)}")
        values = []
        for j in range(25):
            theta = start / mp.sqrt(5) ** j
            nc, nc_tail = determinant_density(theta, False)
            control, control_tail = determinant_density(theta, True)
            difference = nc - control
            tail = nc_tail + control_tail
            scaled = difference / theta**ds
            values.append((theta, difference, scaled, tail))
            print(
                f"  j={j:02d} theta={mp.nstr(theta, 12)} "
                f"F0={mp.nstr(difference, 18)} "
                f"F0/theta^d_s={mp.nstr(scaled, 18)} "
                f"tail<={mp.nstr(tail, 5)}"
            )
            if j == 0 and start in reference:
                discrepancy = abs(difference - reference[start])
                assert discrepancy < mp.mpf("1e-10"), (
                    "High-precision port disagrees with the NumPy calculation",
                    start, discrepancy
                )

        local_exponents = []
        for prev, curr in zip(values, values[1:]):
            local_exponents.append(
                mp.log(curr[1] / prev[1]) / mp.log(1 / mp.sqrt(5))
            )
        print("  local exponents:", " ".join(mp.nstr(x, 14) for x in local_exponents))

        beta = 2 - ds
        q_exact = mp.mpf(3) / 5
        q_from_ds = 5 ** (-beta / 2)
        assert abs(q_from_ds - q_exact) < mp.mpf("1e-70")
        print(
            f"  predicted correction contraction 5^(-(2-d_s)/2)="
            f"{mp.nstr(q_from_ds, 24)}"
        )
        for index in range(len(values) - 5, len(values) - 2):
            r0, r1, r2 = values[index][2], values[index + 1][2], values[index + 2][2]
            c_richardson = (r1 - q_exact * r0) / (1 - q_exact)
            a_richardson = (r0 - c_richardson) / (values[index][0] ** beta)
            increment_ratio = (r2 - r1) / (r1 - r0)
            c_aitken = r0 - (r1 - r0) ** 2 / (r2 - 2 * r1 + r0)
            print(
                f"  tail fit j={index}: C_R={mp.nstr(c_richardson, 24)}, "
                f"A_R={mp.nstr(a_richardson, 24)}, "
                f"q_obs={mp.nstr(increment_ratio, 18)}, "
                f"C_Aitken={mp.nstr(c_aitken, 24)}"
            )

    print("Eight-phase log-periodic amplitude scan:")
    phase_base = mp.mpf("0.2") * mp.mpf(5) ** (-5)
    phase_estimates = []
    for phase_index in range(8):
        phase = mp.mpf(phase_index) / 8
        theta_start = phase_base * mp.mpf(5) ** (-phase / 2)
        phase_values = []
        for j in range(7):
            theta = theta_start / mp.sqrt(5) ** j
            nc, nc_tail = determinant_density(theta, False)
            control, control_tail = determinant_density(theta, True)
            difference = nc - control
            tail = nc_tail + control_tail
            ratio = difference / theta**ds
            phase_values.append((theta, difference, ratio, tail))
        q = mp.mpf(3) / 5
        c_r_4 = (
            phase_values[5][2] - q * phase_values[4][2]
        ) / (1 - q)
        c_r_5 = (
            phase_values[6][2] - q * phase_values[5][2]
        ) / (1 - q)
        a_r_5 = (
            phase_values[5][2] - c_r_5
        ) / phase_values[5][0] ** (2 - ds)
        r4, r5, r6 = (
            phase_values[4][2],
            phase_values[5][2],
            phase_values[6][2],
        )
        c_aitken = r4 - (r5 - r4) ** 2 / (r6 - 2 * r5 + r4)
        q_obs = (r6 - r5) / (r5 - r4)
        phase_estimates.append((phase, c_r_5, c_aitken, a_r_5, q_obs))
        print(
            f"  phase={mp.nstr(phase, 5)} theta0={mp.nstr(theta_start, 12)} "
            f"C_R={mp.nstr(c_r_5, 24)} "
            f"C_Aitken={mp.nstr(c_aitken, 24)} "
            f"A_R={mp.nstr(a_r_5, 18)} q_obs={mp.nstr(q_obs, 16)} "
            f"tail<={mp.nstr(phase_values[6][3], 5)}"
        )

    c_values = [item[1] for item in phase_estimates]
    spread = max(c_values) - min(c_values)
    print(
        f"  phase Richardson spread={mp.nstr(spread, 18)} "
        f"min={mp.nstr(min(c_values), 24)} "
        f"max={mp.nstr(max(c_values), 24)}"
    )

    print("High-precision small-angle calculation passed.")


if __name__ == "__main__":
    main()
