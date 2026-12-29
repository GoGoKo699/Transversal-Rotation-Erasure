# The two penalties for protecting a rotation

The two proofs can be read side by side. Start from a balanced block of $`N=d^2`$ carriers, then add $`k`$ active qudits. In both cases the combinatorial comparison for the $`i`$th extra qudit contains

```math
\frac{N-t+i}{N+i}\longrightarrow\frac34 .
```

A second factor determines how much of this loss the code can recover.

| Symmetry | Second factor | What sets the denominator |
| --- | --- | --- |
| Diagonal | $`(d+i)/(d+i-w_{\min})`$ | The least frequent erased level has count near $`d/4`$ in the filter sum |
| Full | $`(2d-1+i)/(2d-1+i-\mu_d)`$ | The last row of the erased representation has length at most $`t/d`$ |

For [phases](phase-code.md) the second factor approaches four thirds. The error is small enough to absorb all $`k`$ increments. For [full rotations](rotation-bound.md), the ratio of permutation multiplicity to rotation dimension brings in an extra $`d-1`$ in both numerator and denominator. The second factor is then at most eight sevenths in the limit. This ceiling already follows by asking for recovery of the fully symmetric part of the active register.

The two sums use different reference distributions. A count is a property of a basis string. A row of a Young diagram labels a representation of the joint rotation on the erased systems. Substituting counts for rows misses the rotation dimension factor. The [six-qubit calculation](../learning/README.md) isolates that distinction at a single cut size.

## What the comparison costs

The passive data carry the great majority of the logical dimension. They must survive the same run as the active register. Counting them in the rate does not assert that half the physical carriers can implement independent logical gates. Only a sublinear register rotates, and it rotates collectively.

The construction permits dense encoders and contractions. In principle one can draw the arrays, check all the finitely many cut inequalities, keep a passing array and form the contractions by matrix decompositions. Describing the isometries by amplitude tables alone can require exponentially many entries. The theorem prices carriers and success probability, with exact operations in an information-theoretic model. It gives no finite-precision guarantee of an exactly accepted identity.

Allowing a small error on accepted runs would change the rank-one Choi argument. Requiring deterministic recovery would prohibit using the failure branch. Free side information, mixed encoders or a restriction on the complexity of the decoder are different resources. Neither an optimal decay constant nor a maximum attainable rate is needed for this separation.

[Scientific overview](README.md) · [Prior work](../references/README.md) · [Main page](../README.md)
