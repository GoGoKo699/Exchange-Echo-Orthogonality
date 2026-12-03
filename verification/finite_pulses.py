"""Compare two five-spin exchange schedules under a common local drive cap."""

from argparse import ArgumentParser
from itertools import combinations
from math import ceil, pi, sqrt

import numpy as np


IDENTITY_Q = np.array([1.0, 0.0, 0.0, 0.0])
PAULIS = np.array([
    [[0, 1], [1, 0]],
    [[0, -1j], [1j, 0]],
    [[1, 0], [0, -1]],
])
EDGES = list(combinations(range(5), 2))
FIXTURE = (1.0, -0.7, 0.4, 0.2, -0.3, 0.8, -0.6, 0.5, 0.9, -0.4)


def quaternion_product(left, right):
    left_scalar, right_scalar = left[0], right[0]
    left_vector, right_vector = left[1:], right[1:]
    vector = (left_scalar * right_vector + right_scalar * left_vector
              + np.cross(left_vector, right_vector))
    return np.r_[left_scalar * right_scalar - left_vector @ right_vector, vector]


def quaternion_inverse(quaternion):
    return quaternion * np.array([1, -1, -1, -1])


def rotation_matrix(quaternion):
    scalar, x, y, z = quaternion
    cross = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + 2 * (scalar * cross + cross @ cross)


def twirl_quaternions():
    cycle = np.full(4, 0.5)
    powers = [IDENTITY_Q, cycle, quaternion_product(cycle, cycle)]
    return [quaternion_product(flip, power) for flip in np.eye(4) for power in powers]


def apply_twirl(allocations):
    return [np.array([quaternion_product(quaternion, common) for quaternion in frame])
            for frame in allocations for common in twirl_quaternions()]


def schedule_frames():
    phase = 2 * pi * np.arange(5) / 5
    simplex = np.column_stack((np.cos(phase), np.sin(phase),
                               np.cos(2 * phase), np.sin(2 * phase))) / sqrt(2)
    clifford_allocations = []
    for special in range(5):
        frame = np.empty((5, 4))
        frame[special] = 0.5
        frame[[site for site in range(5) if site != special]] = np.eye(4)
        clifford_allocations.append(frame)
    return (("arbitrary", 4, apply_twirl([simplex])),
            ("Clifford", 5, apply_twirl(clifford_allocations)))


def check_first_order(frames, overhead):
    rotations = np.array([[rotation_matrix(quaternion) for quaternion in frame]
                          for frame in frames])
    for first, second in EDGES:
        relative = rotations[:, first].transpose(0, 2, 1) @ rotations[:, second]
        np.testing.assert_allclose(relative.mean(axis=0),
                                   -np.eye(3) / overhead, atol=2e-14)


def transition_vectors(start, end):
    vectors = []
    for previous, target in zip(start, end):
        relative = quaternion_product(target, quaternion_inverse(previous))
        if relative[0] < 0:
            relative = -relative
        direction = relative[1:]
        magnitude = np.linalg.norm(direction)
        if magnitude < 5e-15:
            vectors.append(np.zeros(3))
            continue
        angle = 2 * np.arctan2(magnitude, relative[0])
        vectors.append(angle * direction / magnitude)
    return np.array(vectors)


def order_transitions(frames):
    """Use the same nearest-frame rule in both control classes."""
    unused = list(range(len(frames)))
    start = np.tile(IDENTITY_Q, (5, 1))
    transitions = []
    while unused:
        options = [transition_vectors(start, frames[index]) for index in unused]
        lengths = [float(np.max(np.linalg.norm(vector, axis=1))) for vector in options]
        best = min(range(len(options)), key=lambda i: (round(lengths[i], 12), unused[i]))
        transitions.append((options[best], lengths[best]))
        start = frames[unused.pop(best)]
    return transitions


def five_spin_operators():
    operators = []
    for site in range(5):
        prefix = np.eye(2 ** site)
        suffix = np.eye(2 ** (4 - site))
        operators.append([np.kron(np.kron(prefix, pauli), suffix) for pauli in PAULIS])
    return np.array(operators)


def exchange_hamiltonian(site_operators):
    return sum(coupling * sum(left @ right for left, right in
                             zip(site_operators[first], site_operators[second]))
               for coupling, (first, second) in zip(FIXTURE, EDGES))


def phase_unitary(spectrum, scale):
    energies, basis = spectrum
    return (basis * np.exp(-1j * scale * energies)) @ basis.conj().T


def pulse_unitaries(transitions, drive_rate, drift, site_operators):
    pulses = []
    for vectors, length in transitions:
        generator = np.einsum("ia,iabc->bc", vectors / 2, site_operators)
        during_pulse = (length / drive_rate) * drift
        forward = phase_unitary(np.linalg.eigh(during_pulse + generator), 1)
        reverse = phase_unitary(np.linalg.eigh(during_pulse - generator), 1)
        pulses.append((forward, reverse))
    return pulses


def run_block(pulses, half_dwell):
    unitary = np.eye(len(half_dwell))
    for forward, _ in pulses:
        unitary = half_dwell @ forward @ unitary
    for _, reverse in reversed(pulses):
        unitary = reverse @ half_dwell @ unitary
    return unitary


def uniform_error_bound(overhead, repeats, drift_norm, target_time, pulse_length, drive_rate):
    split_error = ((overhead ** 3 + 1) * (drift_norm * target_time) ** 3
                   / (6 * repeats ** 2))
    pulse_error = drift_norm * repeats * pulse_length / drive_rate
    return min(1, split_error + pulse_error)


def benchmark(schedule, drive_rate, drift, spectrum, target, site_operators,
              target_time, tolerance, max_repeats):
    _, overhead, transitions, clock_length = schedule
    pulses = pulse_unitaries(transitions, drive_rate, drift, site_operators)
    for repeats in range(1, max_repeats + 1):
        duration = overhead * target_time / repeats / (2 * len(transitions))
        half_dwell = phase_unitary(spectrum, duration)
        block = run_block(pulses, half_dwell)
        realized = np.linalg.matrix_power(block, repeats)
        error = np.linalg.norm(realized - target, ord=2)
        if error <= tolerance:
            wall_time = overhead * target_time + repeats * clock_length / drive_rate
            return f"r={repeats:2d}, wall={wall_time:.6f}, norm error={error:.6f}"
    return f"no match for r=1..{max_repeats}"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--rates", type=float, nargs="+",
                        default=(100, 200, 400, 1000, 10000))
    parser.add_argument("--tolerance", type=float, default=0.05)
    parser.add_argument("--time", type=float, default=1)
    parser.add_argument("--max-repeats", type=int, default=20)
    args = parser.parse_args()
    if (any(not np.isfinite(rate) or rate <= 0 for rate in args.rates)
            or not np.isfinite(args.time) or args.time <= 0
            or not 0 < args.tolerance < 1 or args.max_repeats < 1):
        parser.error("use finite positive rates and time, tolerance in (0, 1), and repeats >= 1")

    schedules = []
    for name, overhead, frames in schedule_frames():
        check_first_order(frames, overhead)
        transitions = order_transitions(frames)
        clock_length = 2 * sum(length for _, length in transitions)
        schedules.append((name, overhead, transitions, clock_length))
        print(f"{name}: {len(frames)} frames, round-trip angular path {clock_length:.6f}")

    site_operators = five_spin_operators()
    drift = exchange_hamiltonian(site_operators)
    drift /= np.linalg.norm(drift, ord=2)
    spectrum = np.linalg.eigh(drift)
    target = phase_unitary(spectrum, -args.time)
    print(f"Unit drift norm, target time {args.time:g}, spectral error tolerance {args.tolerance:g}.")
    for rate in args.rates:
        print(f"Drive rate {rate:g}")
        for schedule in schedules:
            result = benchmark(schedule, rate, drift, spectrum, target, site_operators,
                               args.time, args.tolerance, args.max_repeats)
            print(f"  {schedule[0]:9s} {result}")

    print("Sufficient bounds at caps derived with L <= 2*pi*number of frames:")
    for name, overhead, transitions, _ in schedules:
        length_cap = 2 * pi * len(transitions)
        repeats = max(1, ceil(sqrt((overhead ** 3 + 1) * args.time ** 3
                                   / (3 * args.tolerance))))
        rate = 2 * repeats * length_cap / args.tolerance
        bound = uniform_error_bound(overhead, repeats, 1, args.time, length_cap, rate)
        wall_cap = overhead * args.time + repeats * length_cap / rate
        print(f"  {name:9s} r={repeats}, Ω >= {ceil(rate)}, "
              f"wall <= {wall_cap:.6f}, half-diamond <= {bound:.6f}")


if __name__ == "__main__":
    main()
