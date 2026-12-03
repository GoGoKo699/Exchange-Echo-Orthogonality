# Scientific account

An exchange echo uses forward evolution and local controls to simulate the negative of an always-on spin Hamiltonian. For isotropic exchange, an edge responds to the relative orientation of its two local Bloch frames. This reduces the problem to a real geometric question about how a single set of local frames can act on every edge at once.

Start with the [model](model.md) for the universal coupling promise, toggling frame, and resource accounting. The [complete-array proof](optimal-native-time.md) converts the mean edge trace to a quaternion frame potential. The origin of the Clifford penalty is a parity restriction on the integer entries of the frame operator. A scalar conjugation average turns the trace bound into an actual schedule.

The [graph proof](graph-threshold.md) takes a different aspect of the same trace identity. Saturating the single-edge bound in every dwell forces a four-dimensional orthogonal representation, giving a test that applies without graph symmetry. A graph already used in quantum-coloring studies supplies a witness separating arbitrary rotations from Clifford rotations.

The [finite-pulse account](finite-pulses.md) gives a matched comparison for concrete five-spin schedules. The analytical [references](../references/RELATED_WORK.md) and [verification routes](../verification/README.md) identify which claims rely on the model, which ingredients are established, and exactly what the finite checks reproduce.
