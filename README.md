# Exchange Echo Orthogonality

**How much forward evolution does a spin array need to reverse its own dynamics?** Consider a known interaction graph with unknown static isotropic Heisenberg couplings. Fast, addressed single-spin rotations can reverse the exchange Hamiltonian to first order without estimating the individual bonds.

| Complete array | Arbitrary local rotations | Local Clifford rotations |
| --- | ---: | ---: |
| Five spins | **4t** | **5t** |
| Even number of spins, n ≥ 4 | (n − 1)t | (n − 1)t |
| Odd number of spins, n ≥ 5 | (n − 1)t | nt |

The table gives the minimum total time spent evolving under the native Hamiltonian to synthesize the backwards average generator for target duration $`t`$, in the instantaneous-pulse model. Each entry is attained by a schedule independent of the signed coupling strengths. For five spins, assign the vertices of a regular simplex in four dimensions as local control quaternions. A common rotation average turns the relative rotation on each bond into $`-I_3/4`$. In the Clifford case, one spin takes a body-diagonal quaternion and the other four take coordinate quaternions. Rotate the body-diagonal assignment through all five sites and apply the same common average. The resulting coefficient is $`-I_3/5`$ on every bond.

On a general nonempty graph, every protocol requires at least $`3t`$. Arbitrary local rotations attain this bound exactly when vertices can be assigned real four-dimensional unit vectors that are orthogonal along every edge. The cone over the Yu–Oh graph reaches $`3t`$ with these rotations. Every Clifford schedule on the same graph requires at least $`37t/12`$.

## Read the science

| Question | Account |
| --- | --- |
| What does the device supply, and what time does the bound charge? | [Model](science/model.md) |
| Where does the odd-array Clifford penalty come from? | [Optimal native time](science/optimal-native-time.md) |
| Which graphs reach the factor of three? | [Graph threshold](science/graph-threshold.md) |
| How do finite-width pulses and finite echo error affect a comparison? | [Finite-pulse comparison](science/finite-pulses.md) |
| Which parts come from Hamiltonian simulation and graph theory? | [Related work](references/RELATED_WORK.md) |

The [science overview](science/README.md) connects the results. The ideal bounds apply to the first-order average generator. For the two five-spin compilations, a conservative finite-width bound also certifies an echo error of at most 0.05 in half-diamond distance at a shared angular speed cap. In that regime the arbitrary-rotation schedule takes at most $`4.004t`$ of wall time and the Clifford-frame schedule takes at least $`5t`$. These wall-time figures apply to the specified compilations.

## Verify and learn

Run `python3 verification/verify.py` from the repository root to reproduce the integer Clifford-frame and graph checks and verify the three explicit schedules. With NumPy installed, run `python3 verification/finite_pulses.py` for the finite-width comparison. The [verification guide](verification/README.md) explains what the checks establish and shows how to export the schedules.

The [learning route](learning/README.md) uses John Watrous’s *The Theory of Quantum Information* and a [30-milestone map](learning/MILESTONES.md) to connect unitary conjugation, channel distance and the exchange proofs. The [reading guide](llms.txt) points to each result’s source.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
