# Exact native time for complete exchange graphs

For $`K_n`$ with $`n\ge4`$, reversing unknown isotropic exchange for target time $`t`$ requires $`(n-1)t`$ of native dwell with arbitrary local rotations. Local Clifford rotations require $`(n-1)t`$ for even $`n`$ and $`nt`$ for odd $`n`$. The times refer to the first-order generator in the [control model](model.md).

## Reduction to a frame operator

For one dwell, let the local quaternions be $`q_1,\ldots,q_n`$. Define

```math
P=\sum_{i=1}^n q_iq_i^{\mathsf T},
\qquad \delta=\left\lVert P-\frac n4I_4\right\rVert_F^2.
```

Since $`\operatorname{tr}(P)=n`$, the sum of squared overlaps over ordered distinct pairs is

```math
\sum_{i\ne j}(q_i\cdot q_j)^2=\operatorname{tr}(P^2)-n
=\frac{n^2}{4}-n+\delta.
```

The mean trace of the edge matrices in that dwell is therefore

```math
\frac{-3n+4\delta}{n(n-1)}.
```

Every edge of the target has normalized trace $`-3t/T`$. For a given class of local gates, a lower bound on the least defect $`\delta_{\min}`$ yields

```math
\frac{T}{t}\ge \frac{3n(n-1)}{3n-4\delta_{\min}}
```

when the denominator is positive. To attain this bound, start with a minimizing frame. Average its assignments uniformly over site permutations, then apply the common rotation average to each assignment. The permutations choose which local gate to apply at each site. They require no SWAP gates. The resulting scalar edge coefficient is the same for every pair, so the schedule applies to arbitrary independent couplings on $`K_n`$.

## Arbitrary local rotations

The minimum defect is zero. At $`n=4`$, use the four coordinate axes of $`\mathbb{R}^4`$. For $`n\ge5`$, take $`j=0,\ldots,n-1`$ and

```math
q_j=\frac1{\sqrt2}\left(
\cos\frac{2\pi j}{n},\ \sin\frac{2\pi j}{n},\
\cos\frac{4\pi j}{n},\ \sin\frac{4\pi j}{n}\right).
```

The four columns are orthogonal by discrete Fourier orthogonality, and their squared norms are $`n/4`$. At $`n=5`$, these quaternions form a regular simplex with all off-diagonal inner products $`-1/4`$. Each edge already has trace $`-3/4`$, so the twelve common rotations alone suffice to give $`-I_3/4`$.

The spectral majorization bound for fast-local Hamiltonian simulation already gives the unrestricted lower bound on uniform complete exchange. In that instance the interaction matrix is $`(\mathbf 1\mathbf 1^{\mathsf T}-I_n)\otimes I_3`$ with extremal eigenvalues $`n-1`$ and $`-1`$. The quaternion construction here attains the bound for every choice of the individual exchange couplings. [Wocjan, Rötteler, Janzing and Beth, *Physical Review A* 65, 042309 (2002)](https://doi.org/10.1103/PhysRevA.65.042309)

## Clifford rotations

Up to sign, the 24 Clifford quaternion rays have three forms. The $`e_i`$ are the coordinate axes in $`\mathbb R^4`$.

| Type | Quaternion rays | Count |
| --- | --- | ---: |
| Coordinate | $`e_i`$ | 4 |
| Two coordinates | $`(e_i\pm e_j)/\sqrt 2`$ for $`i<j`$ | 12 |
| Four coordinates | $`(\pm1,\pm1,\pm1,\pm1)/2`$ modulo sign | 8 |

These are the lifts of the orientation-preserving cube rotations. Identity and coordinate half-turns give the coordinate rays. Quarter-turns about coordinate axes and half-turns about opposite edge midpoints give the two-coordinate rays. The $`120^\circ`$ rotations about body diagonals give the four-coordinate rays.

For even $`n\ge4`$, the minimum defect is zero. Four coordinate rays give $`P=I_4`$. The following six Clifford rays give $`P=3I_4/2`$.

```math
\begin{gathered}
(1,0,0,0),\quad (1,1,1,1)/2,\quad (-1,1,1,1)/2,\\
(0,1,-1,0)/\sqrt2,\quad (0,0,1,-1)/\sqrt2,\quad
(0,-1,0,1)/\sqrt2.
\end{gathered}
```

The first triple has frame operator $`3/2`$ times the projector onto the span of $`e_0`$ and $`(0,1,1,1)/\sqrt3`$. The second triple has the same frame operator on the orthogonal complement. Every even $`n\ge4`$ is a sum of fours and sixes, so concatenating these tight frames covers all even sizes.

For odd $`n`$, the minimum defect is $`3/4`$. To prove the lower bound, set $`M=4P`$ and let $`c`$ be the count of four-coordinate rays. All entries of $`M`$ are integers. If $`c`$ is odd, all twelve off-diagonal entries are odd, so $`\lVert M-nI_4\rVert_F^2\ge12`$. If $`c`$ is even, all entries of $`M`$ are even, and the four diagonal deviations from $`n`$ each contribute at least one to the squared norm. Any nonzero off-diagonal entry contributes at least another eight together with its symmetric partner.

It remains to consider even $`c`$ with all off-diagonal entries zero. For each $`i\ne j`$, let $`b_{ij}`$ count two-coordinate rays supported on $`\{i,j\}`$, and let $`d_{ij}`$ count four-coordinate rays with opposite signs at $`i`$ and $`j`$. Off-diagonal cancellation gives $`b_{ij}\equiv c/2-d_{ij}\pmod{2}`$. If $`a_i`$ is the parity of the number of minus signs in coordinate $`i`$ across the four-coordinate representatives, then $`d_{ij}\equiv a_i+a_j\pmod{2}`$. Hence $`\sum_{j\ne i} b_{ij}\equiv c/2+\sum_j a_j\pmod{2}`$, independent of $`i`$. Each diagonal entry of $`M`$ is $`c+2\sum_{j\ne i}b_{ij}`$ plus a multiple of four from coordinate rays. All four diagonal entries are thus congruent modulo four. A squared defect below twelve would force the four deviations to be $`+1,+1,-1,-1`$ in some order, using $`\operatorname{tr}(M-nI_4)=0`$. These deviations have different residues modulo four. This proves $`16\delta\ge12`$.

For odd $`n\ge5`$, append one Clifford ray $`q`$ to an even tight frame of size $`n-1`$. The resulting defect is $`\lVert qq^{\mathsf T}-I_4/4\rVert_F^2=3/4`$. At $`n=5`$, a schedule assigns one four-coordinate ray to each site in turn and assigns the four coordinate rays to the other sites. An edge has squared overlap $`1/4`$ in two of the five assignments and zero in the other three. The twelve common rotations turn the averaged edge trace $`-3/5`$ into the matrix $`-I_3/5`$.

## Pauli-only comparison

For Pauli control, the frame operator is diagonal with four nonnegative integer counts summing to $`n`$. The defect is minimized by making the counts differ by at most one. Writing $`n=4m+r`$ for $`0\le r<4`$, this gives

```math
\delta_{\rm Pauli}=\frac{r(4-r)}4,
\qquad \frac{T_{\rm Pauli}}t=\frac{3n(n-1)}{3n-r(4-r)}.
```

In particular, at $`n\equiv2\pmod4`$ the six-ray Clifford construction achieves a native-time saving over every Pauli-only schedule.

## Dwell settings at the five-qubit optimum

Reaching $`T=4t`$ on $`K_5`$ requires at least five different dwell settings. The twelve-setting schedule above is one attainable upper bound.

At optimum each dwell has a tight quaternion frame. Its $`5\times5`$ Gram matrix is $`(5/4)(I_5-vv^{\mathsf T})`$ with $`|v_i|=1/\sqrt5`$, by the rank and unit diagonal conditions. Sign the quaternions so that the Gram matrix has all off-diagonal entries $`-1/4`$, and set $`q_0=1`$ by common left multiplication. Then the four other sites have quaternions $`(-1/4,\sqrt{15}\,n_i/4)`$, where the unit vectors $`n_i`$ are a regular tetrahedron in $`\mathbb R^3`$. Every edge's relative quaternion has scalar part $`-1/4`$. Write its vector part as $`\sqrt{15}\,u_s/4`$ in dwell $`s`$. Equalizing that edge to $`-I_3/4`$ requires

```math
\sum_s w_s u_s=0,\qquad \sum_s w_s u_su_s^{\mathsf T}=I_3/3.
```

The first equality follows from the skew part of the rotation matrix and the second from its symmetric part. These conditions require at least four settings by rank. With exactly four, the columns $`\sqrt{3w_s}\,u_s`$ form a matrix with orthonormal rows and null vector $`(\sqrt{w_s})_s`$. Its Gram matrix has diagonal entries both $`3w_s`$ and $`1-w_s`$, so $`w_s=1/4`$ for all four settings.

Relate each dwell's ordered tetrahedron to a reference tetrahedron $`(n_i)_i`$ by $`O_s\in O(3)`$. The zero first moment on the edges incident to site zero gives $`\sum_s O_s=0`$. For the other edges, the vector part of the relative quaternion is a fixed linear combination, with both coefficients nonzero, of $`O_s(n_j-n_i)`$ and $`\det(O_s)O_s(n_i\times n_j)`$. The cross products span $`\mathbb R^3`$, so their zero first moments also give $`\sum_s\det(O_s)O_s=0`$. Thus the matrices in each determinant class separately sum to zero. A class of one is impossible, and two matrices of the same determinant cannot sum to zero in dimension three. All four belong to the same class. Choosing the first dwell as reference makes $`O_1=I_3`$ and all determinants positive.

Four rotations in $`SO(3)`$ that sum to zero have orthonormal quaternion lifts. Indeed, the formula $`R(a,b)=(a^2-\|b\|^2)I_3+2bb^{\mathsf T}+2a[b]_\times`$ for a unit quaternion $`(a,b)`$ implies $`\sum_s q_sq_s^{\mathsf T}=I_4`$ when $`\sum_s R(q_s)=0`$. Since one rotation is the identity, the other three are half-turns about mutually perpendicular axes. Their common average retains the diagonal in that basis. To give second moment $`I_3/3`$ on an edge incident to site zero, its vector $`n_i`$ must therefore have all three coordinate magnitudes equal to $`1/\sqrt3`$. The tetrahedron consists of four signed body diagonals, and any two of its vertices agree in exactly one sign. Both their difference and their cross product vanish in that common-sign coordinate. The relative vector for this edge therefore has a zero coordinate, and its second moment under the same half-turns cannot be $`I_3/3`$. This rules out four settings.
