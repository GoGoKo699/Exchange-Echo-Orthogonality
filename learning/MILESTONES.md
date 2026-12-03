# Project understanding map

The map contains 30 milestones. Twelve background milestones build the frame and resource model from a single exchange edge. Eighteen research milestones develop the graph criterion, the complete-graph parity law and the implications for finite-time echoes.

The educational anchor is John Watrous’s *The Theory of Quantum Information*. Use the bridge for the specific readings and notation, and the linked science files for the exact statements. [Watrous bridge](ANCHOR_BRIDGE.md) · [Science guide](../science/README.md)

## Route through the project

| Phase | Milestones | Concepts connected |
|---|---|---|
| Background | [M01](#m01-an-exchange-edge)–[M05](#m05-frames-and-relative-rotations) | Exchange edges, local unitary control and relative rotations |
| Background | [M06](#m06-a-positive-dwell-schedule)–[M12](#m12-the-full-inversion-problem) | Dwell weights, independent edge constraints, quaternion geometry and the complete model |
| Research | [M13](#m13-the-threefold-lower-bound)–[M18](#m18-coloring-with-pauli-frames) | The trace lower bound, the finite average and graph saturation |
| Research | [M19](#m19-the-yuoh-cone)–[M20](#m20-the-clifford-obstruction-on-the-cone) | The Yu–Oh cone and its Clifford obstruction |
| Research | [M21](#m21-the-complete-graph-frame-operator)–[M27](#m27-five-spin-schedules) | Frame potentials, Clifford parity and explicit complete-graph schedules |
| Research | [M28](#m28-finite-time-product-error)–[M30](#m30-the-complete-resource-comparison) | Finite-time and finite-pulse comparison and the full resource account |

## Phase I — Background and preliminaries

### M01 An exchange edge

**Central question.** What operator evolves two coupled spins?

**Understanding target.** Use $`J_{ij}(X_iX_j+Y_iY_j+Z_iZ_j)`$ to identify the edge strength and the three equal spin couplings.

**Prerequisites.** None within this map.

**Conceptual connection.** Equality of the three coefficients defines the isotropic input to be reversed.

**Sources.** [Exchange model](../science/model.md) · [Watrous operator tools](ANCHOR_BRIDGE.md#operators-and-local-frames)

### M02 The interaction graph

**Central question.** Which parts of the Hamiltonian are supplied?

**Understanding target.** Distinguish the known support graph from the unknown, independently variable static coefficients $`J_{ij}`$.

**Prerequisites.** [M01](#m01-an-exchange-edge).

**Conceptual connection.** A pulse schedule chosen from the graph must work across the entire specified coefficient family.

**Sources.** [Exchange model](../science/model.md)

### M03 The sign of time evolution

**Central question.** What does an ideal echo implement?

**Understanding target.** Compare forward $`e^{-itH}`$ with the target inverse $`e^{+itH}`$ and identify $`-H`$ as the generator to synthesize.

**Prerequisites.** [M01](#m01-an-exchange-edge).

**Conceptual connection.** A positive-cost control protocol can reverse the generator without a native negative-time step.

**Sources.** [Exchange model](../science/model.md)

### M04 Pauli axes and conjugation

**Central question.** How does a local unitary change the spin couplings?

**Understanding target.** Follow the action of a single-qubit conjugation on the real span of $`X,Y,Z`$ and identify its rotation matrix in $`SO(3)`$.

**Prerequisites.** [M01](#m01-an-exchange-edge).

**Conceptual connection.** A product of local unitaries may generate mixed Pauli products on a particular edge.

**Sources.** [Exchange model](../science/model.md) · [Watrous operator tools](ANCHOR_BRIDGE.md#operators-and-local-frames)

### M05 Frames and relative rotations

**Central question.** Which rotation controls the exchange on one edge?

**Understanding target.** Read the coefficient matrix $`R_i^\mathsf{T}R_j`$ in the convention of the model and distinguish the two local frames from their relative rotation.

**Prerequisites.** [M01](#m01-an-exchange-edge), [M04](#m04-pauli-axes-and-conjugation).

**Conceptual connection.** Two identical local rotations preserve isotropic exchange on their common edge.

**Sources.** [Exchange model](../science/model.md)

### M06 A positive dwell schedule

**Central question.** How does a pulse sequence become a weighted average?

**Understanding target.** Describe local frame changes, positive intervals and the final return to the entrance frame. Write the first-order drift as the sum of conjugated Hamiltonians weighted by dwell time.

**Prerequisites.** [M03](#m03-the-sign-of-time-evolution), [M05](#m05-frames-and-relative-rotations).

**Conceptual connection.** Dividing by total dwell time produces convex weights and fixes the normalization of the time overhead.

**Sources.** [Exchange model](../science/model.md) · [Watrous averaging bridge](ANCHOR_BRIDGE.md#dwell-weights-and-finite-averaging)

### M07 One echo for unknown couplings

**Central question.** Why does a bound on the sum of couplings leave work to do?

**Understanding target.** Explain why independent edge coefficients enforce a separate condition on the averaged $`3\times3`$ table for every edge.

**Prerequisites.** [M02](#m02-the-interaction-graph), [M06](#m06-a-positive-dwell-schedule).

**Conceptual connection.** A scalar or aggregate constraint can give a converse, while construction still requires equality edge by edge.

**Sources.** [Exchange model](../science/model.md) · [Graph threshold](../science/graph-threshold.md)

### M08 Unit quaternions and rays

**Central question.** Why is four-dimensional geometry relevant to a qubit?

**Understanding target.** Associate each local rotation with a unit quaternion $`q\in\mathbb R^4`$ and identify $`q`$ and $`-q`$ as lifts of the same physical rotation.

**Prerequisites.** [M04](#m04-pauli-axes-and-conjugation), [M05](#m05-frames-and-relative-rotations).

**Conceptual connection.** Projectors $`qq^\mathsf{T}`$ and squared inner products depend only on the ray.

**Sources.** [Graph threshold](../science/graph-threshold.md) · [Complete-graph optimum](../science/optimal-native-time.md)

### M09 The trace of a relative rotation

**Central question.** What does the trace say about a pair of frames?

**Understanding target.** Use $`\operatorname{Tr}(R_i^\mathsf{T}R_j)=4(q_i\cdot q_j)^2-1`$ and recognize that its minimum is $`-1`$ for orthogonal quaternion rays.

**Prerequisites.** [M05](#m05-frames-and-relative-rotations), [M08](#m08-unit-quaternions-and-rays).

**Conceptual connection.** The most negative trace corresponds to a relative half-turn in three-dimensional spin space.

**Sources.** [Graph threshold](../science/graph-threshold.md)

### M10 Two control alphabets

**Central question.** What freedom is available to each controller?

**Understanding target.** Distinguish continuously variable local rotations from Clifford rotations, which permute the Pauli axes up to signs.

**Prerequisites.** [M04](#m04-pauli-axes-and-conjugation), [M08](#m08-unit-quaternions-and-rays).

**Conceptual connection.** Both alphabets allow the same finite common averaging, while their available quaternion rays differ.

**Sources.** [Exchange model](../science/model.md) · [Graph threshold](../science/graph-threshold.md) · [Complete-graph optimum](../science/optimal-native-time.md)

### M11 Matrix norms and resource accounting

**Central question.** Which quantities describe a proof defect and a physical echo error?

**Understanding target.** Distinguish the Frobenius norm of a frame defect from the operator norm used in finite-product error bounds. Distinguish native dwell, pulse time and pulse settings.

**Prerequisites.** [M06](#m06-a-positive-dwell-schedule), [M08](#m08-unit-quaternions-and-rays).

**Conceptual connection.** The resource charged by the ideal sharp theorem is the total positive dwell duration.

**Sources.** [Watrous operator tools](ANCHOR_BRIDGE.md#operators-and-local-frames) · [Exchange model](../science/model.md) · [Finite pulses](../science/finite-pulses.md)

### M12 The full inversion problem

**Central question.** What must a schedule accomplish with a given control alphabet?

**Understanding target.** Combine known support, universal edgewise matching, strictly forward dwells, the chosen local frame alphabet and frame restoration into the average-generator task.

**Prerequisites.** [M02](#m02-the-interaction-graph), [M03](#m03-the-sign-of-time-evolution), [M07](#m07-one-echo-for-unknown-couplings), [M09](#m09-the-trace-of-a-relative-rotation), [M10](#m10-two-control-alphabets), [M11](#m11-matrix-norms-and-resource-accounting).

**Conceptual connection.** This single model supports comparisons both across graphs and between frame families.

**Sources.** [Exchange model](../science/model.md)

## Phase II — Research results

### M13 The threefold lower bound

**Central question.** Why does any nonempty exchange graph require at least $`3t`$?

**Understanding target.** Combine the target averaged edge trace $`-3t/T`$ with the least trace $`-1`$ available in a dwell.

**Prerequisites.** [M07](#m07-one-echo-for-unknown-couplings), [M09](#m09-the-trace-of-a-relative-rotation), [M12](#m12-the-full-inversion-problem).

**Conceptual connection.** The lower bound comes from an individual edge and holds even with unequal dwell weights.

**Sources.** [Graph threshold](../science/graph-threshold.md)

### M14 A finite common rotation average

**Central question.** How does a trace turn into the required isotropic matrix?

**Understanding target.** Show that diagonal sign matrices remove off-diagonal entries and cyclic axis permutations make all three diagonal entries equal.

**Prerequisites.** [M05](#m05-frames-and-relative-rotations), [M06](#m06-a-positive-dwell-schedule), [M10](#m10-two-control-alphabets).

**Conceptual connection.** Applying the same rotation to each local frame makes this scalar projection valid on all edges simultaneously.

**Sources.** [Graph threshold](../science/graph-threshold.md) · [Watrous averaging bridge](ANCHOR_BRIDGE.md#dwell-weights-and-finite-averaging)

### M15 The one-edge construction

**Central question.** How do three local half-turns reverse one isotropic edge?

**Understanding target.** Sum the three diagonal tables with one $`+1`$ entry and two $`-1`$ entries. Their normalized average is $`-I_3/3`$.

**Prerequisites.** [M09](#m09-the-trace-of-a-relative-rotation), [M13](#m13-the-threefold-lower-bound), [M14](#m14-a-finite-common-rotation-average).

**Conceptual connection.** This example turns native time overhead into a directly checkable pulse-and-dwell sequence.

**Sources.** [Exchange model](../science/model.md) · [Graph threshold](../science/graph-threshold.md)

### M16 Orthogonality at saturation

**Central question.** What geometry is forced at exactly $`3t`$?

**Understanding target.** Explain why an average can attain the lower trace bound only if every positive-duration frame has orthogonal quaternion rays across each edge.

**Prerequisites.** [M07](#m07-one-echo-for-unknown-couplings), [M08](#m08-unit-quaternions-and-rays), [M13](#m13-the-threefold-lower-bound).

**Conceptual connection.** The constraint is pointwise in time and simultaneous in the graph.

**Sources.** [Graph threshold](../science/graph-threshold.md)

### M17 An orthogonal representation makes a schedule

**Central question.** When does the necessary graph condition also suffice?

**Understanding target.** Assign a real unit vector in four dimensions to each vertex with orthogonality on adjacent vertices. Lift the assignment to rotations and apply the finite common average.

**Prerequisites.** [M14](#m14-a-finite-common-rotation-average), [M16](#m16-orthogonality-at-saturation).

**Conceptual connection.** The construction realizes the exact first-order $`3t`$ threshold using only local frames and a finite set of dwells.

**Sources.** [Graph threshold](../science/graph-threshold.md)

### M18 Coloring with Pauli frames

**Central question.** What does the same condition become for the Pauli subgroup?

**Understanding target.** Identify its four quaternion rays with the coordinate axes and connect distinct adjacent colors to orthogonality.

**Prerequisites.** [M10](#m10-two-control-alphabets), [M16](#m16-orthogonality-at-saturation), [M17](#m17-an-orthogonal-representation-makes-a-schedule).

**Conceptual connection.** A four-coloring provides a concrete sufficient construction while general rotations allow more orthogonal representations.

**Sources.** [Graph threshold](../science/graph-threshold.md)

### M19 The Yu–Oh cone

**Central question.** How can a five-chromatic graph still meet the unrestricted threshold?

**Understanding target.** Place the 13 Yu–Oh rays in a three-dimensional subspace and place the cone apex in the orthogonal direction. Relate the four colors required by the base to the fifth color required by the apex.

**Prerequisites.** [M17](#m17-an-orthogonal-representation-makes-a-schedule), [M18](#m18-coloring-with-pauli-frames).

**Conceptual connection.** The construction isolates geometric orthogonality as the relevant continuous-frame resource.

**Sources.** [Graph threshold](../science/graph-threshold.md) · [Reproduction](../verification/README.md)

### M20 The Clifford obstruction on the cone

**Central question.** Why do Clifford half-turns fail to saturate the cone?

**Understanding target.** Fix the apex frame to the identity and examine the available Clifford half-turn axes. Explain the three-coloring of their orthogonality graph and its conflict with the four-chromatic base.

**Prerequisites.** [M10](#m10-two-control-alphabets), [M16](#m16-orthogonality-at-saturation), [M19](#m19-the-yuoh-cone).

**Conceptual connection.** A sum-of-traces bound gives $`T\ge37t/12`$ for Cliffords on this cone. The exact Clifford optimum remains open here.

**Sources.** [Graph threshold](../science/graph-threshold.md) · [Reproduction](../verification/README.md)

### M21 The complete-graph frame operator

**Central question.** How can all pairwise overlaps be summarized?

**Understanding target.** Use $`P=\sum_i q_iq_i^\mathsf{T}`$ and expand $`\operatorname{Tr}(P^2)`$ as a sum of squared inner products. Remove the diagonal contributions to isolate distinct vertices.

**Prerequisites.** [M08](#m08-unit-quaternions-and-rays), [M09](#m09-the-trace-of-a-relative-rotation), [M11](#m11-matrix-norms-and-resource-accounting).

**Conceptual connection.** Writing $`\|P-nI_4/4\|_F^2`$ exposes the departure from a tight frame as the correction to the time bound.

**Sources.** [Complete-graph optimum](../science/optimal-native-time.md) · [Watrous operator tools](ANCHOR_BRIDGE.md#operators-and-local-frames)

### M22 From the frame defect to optimal time

**Central question.** How can a complete-graph inequality be attained on every edge?

**Understanding target.** Relate the minimum frame defect to an average edge trace. Use reassignment of local frames over vertices and then the finite common average to achieve uniform isotropic coefficients.

**Prerequisites.** [M07](#m07-one-echo-for-unknown-couplings), [M14](#m14-a-finite-common-rotation-average), [M21](#m21-the-complete-graph-frame-operator).

**Conceptual connection.** The reassignment is part of the classical control schedule and involves no physical SWAP gates.

**Sources.** [Complete-graph optimum](../science/optimal-native-time.md)

### M23 Continuous tight frames

**Central question.** How does the unrestricted controller achieve $`T=(n-1)t`$?

**Understanding target.** Use the coordinate basis at $`n=4`$ and the normalized two-frequency trigonometric rows at $`n\ge5`$. Connect their column orthogonality to $`P=nI_4/4`$.

**Prerequisites.** [M21](#m21-the-complete-graph-frame-operator), [M22](#m22-from-the-frame-defect-to-optimal-time).

**Conceptual connection.** Once the frame is tight the edge-symmetrization construction converts the lower bound into an attained optimum.

**Sources.** [Complete-graph optimum](../science/optimal-native-time.md) · [Reproduction](../verification/README.md)

### M24 The Clifford ray catalogue

**Central question.** Which four-dimensional projectors can Clifford controls use?

**Understanding target.** Identify coordinate rays, face diagonals and body diagonals. Explain why every entry of each $`4qq^\mathsf{T}`$ is integral.

**Prerequisites.** [M08](#m08-unit-quaternions-and-rays), [M10](#m10-two-control-alphabets), [M21](#m21-the-complete-graph-frame-operator).

**Conceptual connection.** The integer matrix makes parity constraints on the frame defect available.

**Sources.** [Complete-graph optimum](../science/optimal-native-time.md) · [Reproduction](../verification/README.md)

### M25 Even complete graphs

**Central question.** How can discrete Clifford frames still be tight?

**Understanding target.** Combine a four-ray and a six-ray tight Clifford construction to cover every even size at least four, using repeated rays when required.

**Prerequisites.** [M22](#m22-from-the-frame-defect-to-optimal-time), [M24](#m24-the-clifford-ray-catalogue).

**Conceptual connection.** Frame operators add under concatenation, so the exact ideal times coincide for arbitrary and Clifford controls at even sizes. The Pauli-only alphabet restricts the frame to four basis-axis counts and has an extra time cost at $`n\equiv 2\pmod4`$.

**Sources.** [Clifford rotations](../science/optimal-native-time.md#clifford-rotations) · [Pauli-only comparison](../science/optimal-native-time.md#pauli-only-comparison) · [Reproduction](../verification/README.md)

### M26 Odd complete graphs

**Central question.** What prevents a tighter Clifford frame for odd $`n`$?

**Understanding target.** Track the parity of entries of $`4P-nI_4`$ using the number of body diagonals and the parity restrictions from cancelling off-diagonal entries. Connect the minimum squared integer defect $`12`$ to the schedule that appends one ray to an even tight frame.

**Prerequisites.** [M21](#m21-the-complete-graph-frame-operator), [M22](#m22-from-the-frame-defect-to-optimal-time), [M24](#m24-the-clifford-ray-catalogue), [M25](#m25-even-complete-graphs).

**Conceptual connection.** The arithmetic lower bound applies within each frame, so mixing frames with arbitrary positive weights retains the odd-size overhead $`nt`$.

**Sources.** [Complete-graph optimum](../science/optimal-native-time.md) · [Reproduction](../verification/README.md)

### M27 Five-spin schedules

**Central question.** How does the complete-graph separation appear in a finite example?

**Understanding target.** Compare the continuous simplex frame, with squared overlap $`1/16`$ on each pair, to the Clifford construction rotating the body-diagonal role over five sites. Recover the $`4t`$ and $`5t`$ native dwell costs.

**Prerequisites.** [M14](#m14-a-finite-common-rotation-average), [M22](#m22-from-the-frame-defect-to-optimal-time), [M23](#m23-continuous-tight-frames), [M26](#m26-odd-complete-graphs).

**Conceptual connection.** The integer verifier checks the Clifford defect, while the schedule identities determine the dwell time. The continuous optimum requires at least five distinct settings and the explicit simplex construction uses twelve, so its exact dwell time leaves a separate settings question.

**Sources.** [Complete-graph optimum](../science/optimal-native-time.md) · [Dwell settings at the five-qubit optimum](../science/optimal-native-time.md#dwell-settings-at-the-five-qubit-optimum) · [Reproduction](../verification/README.md)

### M28 Finite-time product error

**Central question.** What survives when the dwells have finite duration?

**Understanding target.** Distinguish matching the first derivative from matching the full operator product. Explain how splitting into cycles and reversing the order can change leading commutator contributions.

**Prerequisites.** [M06](#m06-a-positive-dwell-schedule), [M11](#m11-matrix-norms-and-resource-accounting), [M15](#m15-the-one-edge-construction), [M27](#m27-five-spin-schedules).

**Conceptual connection.** In the symmetric comparison, the ideal splitting term decreases as $`r^{-2}`$ for $`r`$ repetitions. An operator-norm upper bound on unitary error also bounds the half-diamond error of the induced channels.

**Sources.** [Evolution error](../science/model.md#evolution-error) · [Uniform error guarantee](../science/finite-pulses.md#a-uniform-error-guarantee) · [Watrous norms and the echo](ANCHOR_BRIDGE.md#from-a-generator-to-an-echo)

### M29 Bounded-slew controls

**Central question.** How can pulse durations affect the ideal comparison?

**Understanding target.** Account for the additional wall time $`rL/\Omega`$, where $`L`$ sums the largest concurrent rotation angles over one round trip and $`\Omega`$ is the common local angular speed cap. Explain why the bound on drift error during pulses grows with the same added time.

**Prerequisites.** [M10](#m10-two-control-alphabets), [M11](#m11-matrix-norms-and-resource-accounting), [M28](#m28-finite-time-product-error).

**Conceptual connection.** Repetition trades smaller splitting error for longer drive exposure. The comparison certifies a time difference at a common error and speed cap for the two compiled five-spin schedules.

**Sources.** [Control model](../science/finite-pulses.md#control-model) · [Uniform error guarantee](../science/finite-pulses.md#a-uniform-error-guarantee)

### M30 The complete resource comparison

**Central question.** What does exchange echo orthogonality establish across graphs and hardware models?

**Understanding target.** Reconstruct the $`3t`$ quaternion criterion, the continuous and Clifford complete-graph optima, the five-spin and cone witnesses, and the extra assumptions of finite-time comparisons.

**Prerequisites.** [M12](#m12-the-full-inversion-problem), [M17](#m17-an-orthogonal-representation-makes-a-schedule), [M20](#m20-the-clifford-obstruction-on-the-cone), [M23](#m23-continuous-tight-frames), [M25](#m25-even-complete-graphs), [M26](#m26-odd-complete-graphs), [M27](#m27-five-spin-schedules), [M28](#m28-finite-time-product-error), [M29](#m29-bounded-slew-controls).

**Conceptual connection.** The linked proofs establish ideal native-time results, and the finite-pulse evidence tests the consequences under its explicit parameters.

**Sources.** [Exchange model](../science/model.md) · [Graph threshold](../science/graph-threshold.md) · [Complete-graph optimum](../science/optimal-native-time.md) · [Finite pulses](../science/finite-pulses.md) · [Reproduction](../verification/README.md)
