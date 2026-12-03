#!/usr/bin/env python3
"""Check first-order exchange-echo claims and export explicit dwell frames."""

import argparse
from itertools import combinations, product
import json
from math import cos, pi, sin, sqrt


SCHEDULE_NAMES = ("simplex-k5", "clifford-k5", "yu-oh-cone")
IDENTITY_3 = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
IDENTITY_4 = tuple(int(i == j) for i in range(4) for j in range(4))
BASIS_4 = tuple(IDENTITY_4[4 * i:4 * i + 4] for i in range(4))


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def transpose(matrix):
    return tuple(zip(*matrix))


def multiply(a, b):
    columns = transpose(b)
    return tuple(tuple(dot(row, column) for column in columns) for row in a)


def quaternion_to_rotation(q):
    """Return the adjoint rotation for q = (w, x, y, z)."""
    w, x, y, z = q
    return (
        (1 - 2 * (y*y + z*z), 2 * (x*y - w*z), 2 * (x*z + w*y)),
        (2 * (x*y + w*z), 1 - 2 * (x*x + z*z), 2 * (y*z - w*x)),
        (2 * (x*z - w*y), 2 * (y*z + w*x), 1 - 2 * (x*x + y*y)),
    )


def signed_cyclic_rotations():
    for shift in range(3):
        for a, b in product((-1, 1), repeat=2):
            signs = (a, b, a*b)
            yield tuple(
                tuple(signs[i] if (i + shift) % 3 == j else 0 for j in range(3))
                for i in range(3)
            )


def twirl_frames(assignments):
    """Apply a common right rotation to each assignment of quaternions."""
    common_rotations = tuple(signed_cyclic_rotations())
    frames = []
    for assignment in assignments:
        rotations = tuple(map(quaternion_to_rotation, assignment))
        for common in common_rotations:
            frames.append(tuple(multiply(rotation, common) for rotation in rotations))
    return frames


def projector_times_four(vector, factor):
    return tuple(factor * x * y for x in vector for y in vector)


def coordinate_pair_rays(dimension):
    return [
        tuple(1 if k == i else sign if k == j else 0 for k in range(dimension))
        for i, j in combinations(range(dimension), 2)
        for sign in (-1, 1)
    ]


def clifford_projectors():
    basis = [projector_times_four(q, 4) for q in BASIS_4]
    face = [projector_times_four(q, 2) for q in coordinate_pair_rays(4)]
    body = [projector_times_four((1, *signs), 1) for signs in product((-1, 1), repeat=3)]
    return basis + face + body


def frame_defect(projectors):
    n = len(projectors)
    defects = (sum(values) - n*a for values, a in zip(zip(*projectors), IDENTITY_4))
    return sum(value*value for value in defects)


def check_clifford_projectors():
    rays = clifford_projectors()
    require(len(set(rays)) == 24, "Expected 24 distinct Clifford rays")
    best_defect = min(frame_defect(projectors) for projectors in combinations(rays, 5))
    require(best_defect == 12, "Incorrect K5 Clifford defect")
    require(frame_defect(rays[:4] + [rays[0]]) == 12, "K5 repeated-ray case failed")
    require(frame_defect(rays[:4]) == 0, "K4 tight frame failed")
    six = [
        rays[0],
        projector_times_four((1, 1, 1, 1), 1),
        projector_times_four((-1, 1, 1, 1), 1),
        projector_times_four((0, 1, -1, 0), 2),
        projector_times_four((0, 0, 1, -1), 2),
        projector_times_four((0, -1, 0, 1), 2),
    ]
    require(frame_defect(six) == 0, "K6 tight frame failed")
    print("Clifford projectors (exact): K4 and K6 are tight, K5 minimum defect is 12")


def yu_oh_rays():
    axes = list(IDENTITY_3)
    body = [(1, *signs) for signs in product((-1, 1), repeat=2)]
    return axes + coordinate_pair_rays(3) + body


def orthogonality_edges(vectors):
    return [(i, j) for i, j in combinations(range(len(vectors)), 2)
            if dot(vectors[i], vectors[j]) == 0]


def coloring(n, edges, palette_size):
    adjacent = [set() for _ in range(n)]
    for i, j in edges:
        adjacent[i].add(j)
        adjacent[j].add(i)
    colors = {}

    def search():
        if len(colors) == n:
            return dict(colors)
        available = {
            i: set(range(palette_size)) - {colors[j] for j in adjacent[i] if j in colors}
            for i in range(n) if i not in colors
        }
        vertex = min(available, key=lambda i: (len(available[i]), -len(adjacent[i]), i))
        for color in sorted(available[vertex]):
            colors[vertex] = color
            answer = search()
            if answer is not None:
                return answer
            del colors[vertex]
        return None

    return search()


def check_yu_oh():
    vectors = yu_oh_rays()
    edges = orthogonality_edges(vectors)
    require(len(vectors) == 13 and len(edges) == 24, "Unexpected Yu–Oh graph size")
    require(coloring(len(vectors), edges, 3) is None, "Unexpected Yu–Oh 3-coloring")
    witness = coloring(len(vectors), edges, 4)
    require(witness is not None and all(witness[i] != witness[j] for i, j in edges),
            "Yu–Oh 4-coloring failed")
    axes = vectors[:9]
    axis_edges = orthogonality_edges(axes)
    require(coloring(len(axes), axis_edges, 3) is not None, "Clifford π-axis 3-coloring failed")
    print("Yu–Oh graph (exact): 13 vertices, 24 edges, chromatic number 4")


def normalized(vector):
    norm = sqrt(dot(vector, vector))
    return tuple(component / norm for component in vector)


def example_schedule(name):
    """Return (T/t, edges, equal-duration frames) for a named example."""
    if name == "simplex-k5":
        simplex = [
            normalized((cos(angle), sin(angle), cos(2*angle), sin(2*angle)))
            for angle in (2*pi*j/5 for j in range(5))
        ]
        return 4, list(combinations(range(5), 2)), twirl_frames([simplex])
    if name == "clifford-k5":
        assignments = []
        for special in range(5):
            frame = list(BASIS_4)
            frame.insert(special, (0.5, 0.5, 0.5, 0.5))
            assignments.append(frame)
        return 5, list(combinations(range(5), 2)), twirl_frames(assignments)
    if name == "yu-oh-cone":
        vectors = yu_oh_rays()
        edges = orthogonality_edges(vectors) + [(i, len(vectors)) for i in range(len(vectors))]
        frame = [normalized((0, *vector)) for vector in vectors] + [BASIS_4[0]]
        return 3, edges, twirl_frames([frame])
    raise ValueError(f"Unknown schedule {name!r}")


def check_schedule(name):
    overhead, edges, frames = example_schedule(name)
    error = 0.0
    for i, j in edges:
        relative = [multiply(transpose(frame[i]), frame[j]) for frame in frames]
        for a, b in product(range(3), repeat=2):
            coefficient = sum(matrix[a][b] for matrix in relative) / len(frames)
            target = -IDENTITY_3[a][b] / overhead
            error = max(error, abs(coefficient - target))
    require(error < 1e-12, f"{name} edge coefficients deviate by {error:.3g}")
    print(f"{name}: {len(frames)} frames, {len(edges)} edges, T/t = {overhead}, "
          f"max coefficient error {error:.2e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schedule", choices=SCHEDULE_NAMES, help="write one example as JSON")
    args = parser.parse_args()
    if args.schedule:
        overhead, edges, frames = example_schedule(args.schedule)
        schedule = {
            "native_time_over_target_time": overhead,
            "edges": edges,
            "dwell_fraction": 1 / len(frames),
            "adjoint_rotation_frames": frames,
        }
        print(json.dumps(schedule))
        return
    check_clifford_projectors()
    check_yu_oh()
    for name in SCHEDULE_NAMES:
        check_schedule(name)


if __name__ == "__main__":
    main()
