# Exchange reversal with local rotations

Let $`G=(V,E)`$ be a known simple graph on qubits. During a native dwell the qubits evolve under

```math
H(J)=\sum_{ij\in E}J_{ij}\,\boldsymbol\sigma_i^{\mathsf T}\boldsymbol\sigma_j,
\qquad \boldsymbol\sigma_i=(X_i,Y_i,Z_i)^{\mathsf T}.
```

The real couplings are unknown, independent parameters and may have either sign. The target is evolution under $`-H(J)`$ for time $`t>0`$. The control sequence may depend on the graph. It uses instantaneous local gates, positive native dwell durations and a final local gate that restores the original frame. The resource $`T`$ is the sum of native dwell durations. The model has no ancillary qubits, measurements or control over individual couplings.

We compare arbitrary single-qubit rotations with single-qubit Clifford rotations. A Clifford rotation permutes the Pauli axes with signs and preserves orientation. The Pauli-only class uses the identity and half-turns about the coordinate axes.

## Average generator

Let $`U_{i,s}`$ be the cumulative local gate at site $`i`$ in dwell $`s`$, with adjoint rotation $`R_{i,s}\in SO(3)`$ defined by $`U_{i,s}^{\dagger}\boldsymbol\sigma_i U_{i,s}=R_{i,s}\boldsymbol\sigma_i`$. Let $`w_s`$ be the fraction of total native dwell time spent in that frame. Each edge matrix in the average generator must satisfy

```math
\sum_s w_s R_{i,s}^{\mathsf T}R_{j,s}=-\frac{t}{T}I_3,
\qquad w_s>0,\qquad \sum_s w_s=1.
```

This condition follows by comparing the independent coupling coefficients and the Pauli products on each edge. It is sufficient because the displayed equality sets the entire time-integrated generator to $`-tH(J)`$.

Use a unit quaternion $`q_{i,s}\in\mathbb{R}^4`$ to represent $`R_{i,s}`$, with either sign of $`q_{i,s}`$ representing the same rotation. The scalar part of the relative quaternion is $`q_{i,s}\cdot q_{j,s}`$. The relative rotation therefore has trace

```math
\operatorname{tr}(R_{i,s}^{\mathsf T}R_{j,s})
=4(q_{i,s}\cdot q_{j,s})^2-1.
```

## Converting edge traces into edge matrices

Use each of the twelve common rotations $`C`$ formed by a cyclic permutation of the three axes and a diagonal sign flip with determinant $`+1`$. Replace a frame $`(R_i)_i`$ by the twelve frames $`(R_i C)_i`$, each with one twelfth of its original dwell. The edge matrix $`M=R_i^{\mathsf T}R_j`$ becomes $`C^{\mathsf T}MC`$. Averaging over the four sign flips removes off-diagonal entries. Averaging over the three cyclic permutations equalizes the diagonal entries, so the new average is $`\operatorname{tr}(M)I_3/3`$ on every edge. The common rotations are Clifford gates. The construction therefore applies to both principal control classes. A Pauli-only frame already has diagonal edge matrices, and the same diagonal symmetrization can be implemented within that class by relabeling the local Pauli axes in the schedule.

## Evolution error

The edge condition concerns the first-order generator. To approximate the target unitary at fixed $`t`$, repeat the schedule in $`r`$ shorter cycles, scaling every dwell in each cycle by $`1/r`$. The total native dwell remains $`T`$. For fixed graph, couplings and schedule, the Lie product formula gives error $`O(r^{-1})`$ in operator norm. A symmetric schedule that runs half of each dwell in forward order and half in reverse order gives $`O(r^{-2})`$ and the same total dwell. The constants depend on the toggled Hamiltonians. Physical pulse durations and their errors enter a different control model.

The average-Hamiltonian control setting and its positive-time formulation follow earlier work on Hamiltonian simulation with fast local controls. [Wocjan, Rötteler, Janzing and Beth, *Physical Review A* 65, 042309 (2002)](https://doi.org/10.1103/PhysRevA.65.042309)
