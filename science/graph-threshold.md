# The threefold reversal threshold

For a nonempty exchange graph, native dwell $`T=3t`$ is attainable with arbitrary local rotations exactly when the graph admits an orthogonal representation in $`\mathbb{R}^4`$. Here an orthogonal representation assigns a real unit vector to every vertex and makes adjacent vectors orthogonal. Nonadjacent vertices may share a vector.

## Proof

Every relative rotation has trace at least $`-1`$, so the average trace $`-3t/T`$ required on each edge gives $`T\ge3t`$. Achieving equality forces every edge to have trace $`-1`$ in every positive-dwell frame. By the [quaternion trace formula](model.md), this means exactly that adjacent quaternions are orthogonal. Conversely, use any such orthogonal representation as a frame and apply the twelve common rotations. The average matrix on every edge is $`-I_3/3`$.

For Pauli-only control, the allowed quaternion rays are the four coordinate axes. Requiring orthogonality on adjacent vertices is equivalent to proper four-colorability. Relabeling the three Pauli axes by the three cyclic permutations of the axes gives an attaining schedule from a four-coloring.

## A graph that separates Clifford and arbitrary rotations

Take the 13 rays in $`\mathbb R^3`$ listed below, join orthogonal rays by edges, and add a fourteenth vertex adjacent to all thirteen. This is the cone over the Yu–Oh orthogonality graph, also studied by Mančinska and Roberson in graph coloring. [Mančinska and Roberson, *Oddities of quantum colorings*](https://arxiv.org/abs/1801.03542)

| Rays in the base | Count |
| --- | ---: |
| Coordinate axes $`e_i`$ for $`i=1,2,3`$ | 3 |
| Face diagonals $`(e_i\pm e_j)/\sqrt2`$ for $`1\le i\lt j\le3`$ | 6 |
| Body diagonals $`(\pm1,\pm1,\pm1)/\sqrt3`$ modulo sign | 4 |

As quaternions take the apex to $`(1,0,0,0)`$ and embed each base ray $`v`$ as $`(0,v)`$. This gives an orthogonal representation in dimension four. The base contains 24 edges, comprising three among coordinate axes, six from coordinate axes to face diagonals, three between face diagonals of the same support, and twelve from body diagonals to face diagonals. The cone has 37 edges and the quaternion schedule reaches $`3t`$.

To see why the base requires four colors, first give the coordinate axes distinct colors. For each coordinate pair, its two face diagonals are adjacent to each other and to the omitted axis, so they must get the two colors of the supporting axes in a three-coloring. In the three face-diagonal pairs, there are exactly two selections of one ray per pair that use all three colors. Each selection is the complement of the other. Write the selected signs as $`s_{12},s_{13},s_{23}`$. The two selections therefore have opposite sign products. The face diagonals orthogonal to a body diagonal with signs $`h_i`$ have $`s_{ij}=-h_i h_j`$. The sign patterns with product $`-1`$ are precisely the patterns of face-diagonal neighbors of the four body diagonals. One body diagonal therefore sees all three colors. Four colors suffice by using the fourth color for all body diagonals, which are pairwise nonorthogonal.

Suppose a Clifford frame reached edge trace $`-1`$ on all 37 edges. Multiply all local frames on the left by the inverse of the apex Clifford, leaving the relative edge matrices unchanged. The apex becomes the identity, and each base vertex must then be a Clifford half-turn. Its axis is one of the nine coordinate and face-diagonal rays in $`\mathbb R^3`$. These nine rays have a three-colorable orthogonality graph. Give the three coordinate axes distinct colors and assign the two face diagonals on each support the two corresponding colors. Face diagonals on different supports are nonorthogonal. This would give a three-coloring of the base, a contradiction.

At least one edge of every Clifford frame therefore has trace above $`-1`$. The possible Clifford relative rotation angles are $`0,\pi/2,2\pi/3,\pi`$, so any such edge has trace at least zero. Summing over edges and averaging dwell frames gives $`-111t/T\ge-36`$, hence

```math
T_{\mathrm{Clifford}}\ge \frac{37}{12}t\gt 3t.
```

This lower bound applies for any number of Clifford dwell frames and any positive weights. The exact Clifford optimum for the cone remains to be determined.
