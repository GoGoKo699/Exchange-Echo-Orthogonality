# Finite pulse comparison on five spins

The $`4t`$ and $`5t`$ optima refer to native dwell time with instantaneous pulses. To test whether the gap survives a common finite control budget, compile both schedules under the same per-spin angular speed cap $`\Omega`$. Count both dwells and pulse widths and keep the exchange Hamiltonian active during the pulses.

## Control model

For each schedule let $`\gamma=4`$ or $`5`$. The arbitrary-rotation schedule uses the 12 conjugates of the quaternion simplex. The Clifford schedule chooses each site once for the body diagonal and assigns the four coordinate axes to the remaining sites in increasing site order. Apply the same 12 conjugations to each allocation. These schedules have 12 and 60 equal-weight dwell frames.

Both schedules start at the identity. Order the forward frames by repeatedly choosing the closest unused frame, with distance given by the largest of the five shortest rotation angles. Break ties by the original frame ordering. In each transition drive every spin along its shortest local rotation with a constant laboratory control Hamiltonian. The interval lasts $`\max_i \theta_i/\Omega`$, so all five spin rotations finish together. This realizes the speed cap without serializing simultaneous local controls.

Traverse the frame list forward and then reverse both the traversal and the local drives. Split each frame's dwell equally between the two passes. This restores the control frame and makes the instantaneous-pulse comparator symmetric in time. Repeat this block $`r`$ times, each with total dwell $`\gamma t/r`$. If $`L`$ denotes the sum of the largest local rotation angles of all transitions in one round trip, the actual wall time is

```math
T_{\mathrm{wall}}=\gamma t+rL/\Omega .
```

A common control rate leaves the durations of the two paths free to differ. The Clifford comparator has Clifford dwell frames and shortest continuous rotations between them.

## A uniform error guarantee

Let $`h`$ be any upper bound on $`\lVert H\rVert`$. For example, $`h=3\sum_{ij}|J_{ij}|`$ suffices, so a certified coupling bound can be used without estimating the individual couplings. Write $`\mathcal{U}_{\rm wall}`$ for the compiled channel and $`\mathcal{U}_{\rm target}`$ for conjugation by $`e^{iHt}`$. Then

```math
\frac12\left\lVert\mathcal{U}_{\rm wall}-\mathcal{U}_{\rm target}\right\rVert_\diamond
\le \min\!\left\{1,\,
\frac{(\gamma^3+1)(ht)^3}{6r^2}+\frac{h r L}{\Omega}\right\}.
```

For the pulse term, compare each constant-drive propagator with the same drive with the exchange drift removed during that transition. Duhamel's formula bounds their difference in operator norm by $`h\Delta`$ for a transition of duration $`\Delta`$. Telescoping over all transitions gives the second term.

For the splitting term, scale the ideal dwell durations in one block by a common real parameter $`s`$. The resulting propagator $`U(s)`$ has $`U'(0)=iHt/r`$ because of the edgewise average. The palindrome gives $`U(-s)=U(s)^{-1}`$, so its second derivative at zero also matches the target block. For products of unitary exponentials the norm of the third derivative is at most the cube of the sum of the norms of their generators, by the product rule. The total generator norm is bounded by $`\gamma ht/r`$ for the scheduled block and by $`ht/r`$ for the target. Bound both Taylor remainders at $`s=1`$ and telescope over $`r`$ repetitions. The half-diamond distance between unitary channels is bounded by the operator-norm distance between their unitaries, including with a reference.

For $`ht=1`$ and a half-diamond tolerance of 0.05, the bound certifies both schedules at the common cap $`\Omega/h=438000`$. Use 21 arbitrary-rotation blocks and 29 Clifford blocks. The elementary upper bound $`L\le 2\pi\times\text{number of frames}`$ gives the wall times below. The displayed upper limits are rounded upward.

| Dwell frames | Repeats | Wall time divided by $`t`$ | Half-diamond guarantee |
| --- | ---: | ---: | ---: |
| Arbitrary rotations | 21 | at most 4.004 | 0.05 |
| Clifford | 29 | between 5 and 5.025 | 0.05 |

This gives a finite-width advantage for these two compilations at a matched target error. The bound is uniform in the exchange coefficients and deliberately conservative in the speed it requires.

## Numerical comparison

[The verifier](../verification/finite_pulses.py) uses ten mixed-sign edge weights on five spins and rescales them to $`\lVert H\rVert=1`$. The target has $`t=1`$. It exponentiates the 32-dimensional drift-plus-drive Hamiltonian during each transition and measures the spectral norm difference from the exact target unitary. Search over one through twenty repeats within each pulse family. Since wall time increases with the repeat count, report the first passing schedule at tolerance 0.05.

| Common drive cap $`\Omega/h`$ | Arbitrary rotations | Clifford |
| ---: | --- | --- |
| 200 | No pass in the tested range | No pass in the tested range |
| 400 | One block, time $`4.128697t`$, error 0.036789 | No pass in the tested range |
| 1000 | One block, time $`4.051479t`$, error 0.031146 | No pass in the tested range |
| 10000 | One block, time $`4.005148t`$, error 0.031529 | One block, time $`5.025133t`$, error 0.006481 |

The finite calculations use one coupling fixture and one ordering rule. The slower Clifford schedule can have lower error at the same repeat count, as at the highest tabulated drive cap. A finite-width optimum would require optimizing the frame order, dwell weights, and control trajectories together. The instantaneous Clifford lower bound does not apply to arbitrary use of exchange during shaped pulses.

From the repository root, run `python verification/finite_pulses.py` with NumPy installed. The `--rates`, `--tolerance`, `--time` and `--max-repeats` options vary the numerical comparison.
