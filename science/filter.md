# A contraction on the surviving qudits

For a fixed cut order the output as $`B\otimes E`$, with the second factor inaccessible. Write the code in an orthonormal basis of that factor,

```math
V|\psi\rangle=\sum_e A_e|\psi\rangle\otimes|e\rangle .
```

Group these amplitudes into a single matrix

```math
T:L\otimes E^*\to B,\qquad
T(|\psi\rangle\otimes\langle e|)=A_e|\psi\rangle ,
\qquad G=T^\dagger T .
```

The dual space $`E^*`$ keeps track of the contractions with bras. Under a change of physical basis it carries the conjugate representation. Its index will be discarded at the end of recovery.

## Exact criterion

A probability $`p`$ is attainable on this cut exactly when some matrix $`X`$ on $`E^*`$ satisfies

```math
X\succeq0,\qquad I_L\otimes X\preceq G,\qquad
\mathrm{Tr}\,X=p .
```

This form of probabilistic quantum error correction is inherited. See the [source comparison](../references/README.md). The identity on the entire logical space is what protects coherences between different logical sectors.

**Necessity.** If $`K_j`$ are accepted Kraus operators, the composite operators are $`K_{j} A_{e}`$. The Choi matrix of the accepted channel is a positive multiple of a rank-one projector onto the vectorized identity, or zero. Since it is a sum of positive rank-one terms, each composite is $`c_{je} I_L`$. Stack $`K_j`$ into a contraction $`D`$ by recording the index $`j`$ in an auxiliary space. Then $`DT=I_L\otimes C`$, with $`C=(c_{je})`$. Taking Gram matrices gives the criterion with $`X=C^\dagger C`$.

**Sufficiency.** Let $`F=I_L\otimes\sqrt X`$. Every vector killed by $`T`$ is killed by $`F`$. On the range of $`T`$ define $`D(Tv)=Fv`$. This is well defined and contractive because $`\|Fv\|\le\|Tv\|`$. Set it to zero on the orthogonal complement. Equivalently,

```math
D=(I_L\otimes\sqrt X)T^+ ,
```

where $`T^+`$ is the Moore–Penrose inverse. Apply $`D`$ on success, discard the extra output factor, and complete the measurement with failure effect $`I_B-D^\dagger D`$. The composite Kraus scalars are the entries of $`\sqrt X`$, whose squared moduli sum to $`p`$. The decoder uses the code and the locations alone.

## Why the full matrix matters

Consider the isometry taking $`|i\rangle`$ to $`|i\rangle_B|+\rangle_E`$ for a logical qubit. Now replace the survivor in the second codeword by $`Z|1\rangle`$ only in the branch $`e=1`$. Equivalently the codewords become $`|0\rangle|+\rangle`$ and $`|1\rangle|-\rangle`$. The lost computational counts are still fair for both words. The environment can nevertheless distinguish them perfectly. A feasible $`X`$ must be supported on both of two orthogonal lines and is zero. In the [phase construction](phase-code.md), a lower bound on the whole Gram matrix rules out exactly this kind of error.

In the [single-pulse code](pulse.md), the same index can appear at many survivor weights. The Gram contributions add before the common accepted weight is chosen.

[Next, the full-rotation bound](rotation-bound.md) · [Overview](README.md)
