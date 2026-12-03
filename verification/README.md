# Verify the exchange echoes

Run from the repository root with Python 3.8 or later. The verifier uses the standard library.

```sh
python3 verification/verify.py
```

The integer checks evaluate the scaled frame defect $`\|4P-nI_4\|_F^2`$ for all 42,504 sets of five distinct Clifford rays and verify the tight four- and six-ray frames. A repeated ray contributes one squared overlap, which already forces a defect of at least 12 at $`n=5`$. The graph check builds the Yu–Oh orthogonality graph from integer ray coordinates and verifies its chromatic number is four. It also checks that the graph of Clifford $`\pi`$ axes is 3-colorable. See the [native-time proof](../science/optimal-native-time.md) and the [graph threshold](../science/graph-threshold.md).

For each schedule the verifier computes the average of $`R_i^{\mathsf T}R_j`$ on every edge and compares each coefficient with $`-tI_3/T`$. The matrix calculation uses floating-point arithmetic with a coefficient tolerance of $`10^{-12}`$.

| Schedule | Edges | Dwell frames | Native time $`T/t`$ |
| --- | ---: | ---: | ---: |
| Five-spin simplex | 10 | 12 | 4 |
| Five-spin Clifford | 10 | 60 | 5 |
| Yu–Oh cone | 37 | 12 | 3 |

## Export a schedule

```sh
python3 verification/verify.py --schedule simplex-k5 > simplex-k5.json
```

Use `clifford-k5` or `yu-oh-cone` for the other examples. The export gives edges indexed from zero, the total native time in units of the target reversal time, and the fraction of that native time allocated to each frame. Each frame gives one $`3\times3`$ adjoint rotation per spin. If $`U_i`$ implements $`R_i`$ by $`U_i\sigma_aU_i^\dagger=\sum_b (R_i)_{ba}\sigma_b`$, the toggled drift has edge matrix $`R_i^{\mathsf T}R_j`$. The frame must be restored at the end of the schedule. The edge coefficients certify the first-order average generator under the pulse model specified in the [model](../science/model.md).

## Reproduce the bounded-speed example

With NumPy installed, run `python3 verification/finite_pulses.py`. The script reports each schedule's round-trip angular path, wall time and operator-norm error against the exact five-spin target. It also evaluates the sufficient analytical error bound using a conservative upper bound on angular path length. The [finite-pulse account](../science/finite-pulses.md) gives the coupling fixture, slew model and proof of the error bound.
