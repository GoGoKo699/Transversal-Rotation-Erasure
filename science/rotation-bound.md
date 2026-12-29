# Why the rotation group suppresses acceptance

We need only one set of inputs to bound a decoder that works for every input. Fix a pure state on the passive register and restrict the active part to the fully symmetric subspace. Even this subspace must be recovered at the full success probability. Compressing the [Gram inequality](filter.md) to those logical columns keeps the same $`X`$.

For the calculation write $`n=dq+k`$, $`N=dq`$, $`S=N-t`$ and $`s=n-t=S+k`$, with $`t\le N`$. We specialize to $`q=d`$ at the end.

## 1. Label the rotations

By Schur–Weyl duality the space of $`m`$ physical systems decomposes as

```math
(\mathbb C^d)^{\otimes m}
=\bigoplus_{\nu\vdash m} U_\nu\otimes M_\nu .
```

Partitions have at most $`d`$ rows, padded with zeros. The rotations act on $`U_\nu`$, permutations on $`M_\nu`$. Write $`h_\nu=\dim U_\nu`$ and $`f_\nu=\dim M_\nu`$. The [two dimension formulas](../learning/bridge.md) give

```math
A_m(\nu)=\frac{f_\nu}{h_\nu}
=m!\prod_{i=1}^d\frac{(d-i)!}{(\nu_i+d-i)!}.
```

On $`SU(d)`$ labels differing by a common row shift represent the same action. At a fixed total size the shift is fixed. Thus the symmetric logical representation has exactly one physical label,

```math
\lambda=(q+k,q,\ldots,q).
```

An intertwining isometry on this restricted input has the form $`v\mapsto v\otimes z`$ with a unit vector $`z\in M_\lambda`$. This uses the identification of the symmetric input with $`U_\lambda`$ after a determinant twist.

## 2. Average the inequality, keeping its direction

Fix the positions of a cut and permute the physical outputs of the encoder uniformly. Each permuted code has an accepted operation for this cut, by using the decoder for the corresponding original loss set and reordering survivors. Every such operation succeeds with probability at least the original worst-case guarantee $`p`$. Average their feasible inequalities. The result is

```math
I_{U_\lambda}\otimes\bar X\preceq\bar G,\qquad
\mathrm{Tr}\,\bar X\ge p .
```

This bounds the original code without supposing that a random choice of permutations is available to it. Since $`M_\lambda`$ is irreducible under permutations, averaging replaces $`zz^\dagger`$ by $`I/f_\lambda`$ in all quadratic expressions.

The averaged Gram matrix commutes with the simultaneous rotation on $`U_\lambda\otimes E^*`$ and with erased-position permutations. The first follows because $`T`$ intertwines that action with the rotation on the survivors. The second follows from averaging. Averaging $`\bar X`$ under these same actions preserves the inequality and trace. On the erased sector dual to partition $`\mu\vdash t`$ it is now a scalar $`x_\mu`$ times the identity. Consequently

```math
p\le \sum_\mu h_\mu f_\mu x_\mu .
```

## 3. Test a rotation that the survivors must carry

The tensor product $`U_\lambda\otimes U_\mu^*`$ contains the highest-weight component

```math
\beta=\lambda-(\mu_d,\mu_{d-1},\ldots,\mu_1).
```

Indeed the dual has the reversed, negated highest weight, and the tensor of the two highest-weight vectors has their summed weight. This weight occurs once because both highest-weight lines are one dimensional and all other weights subtract positive roots. Equivalently one can read the unique leading monomial off the product of the two Weyl characters, using inverse variables for the dual. Its total size is $`s`$.

If $`\mu_1\gt q`$, the last coordinate of $`\beta`$ is negative. No polynomial representation on $`s`$ qudits has that label, and the fixed size prevents adding a determinant shift. The intertwiner $`T`$ vanishes on this component, forcing $`x_\mu=0`$.

Otherwise this component occurs among the survivors. We claim

```math
x_\mu\le \frac{A_s(\beta)}{A_n(\lambda)} .
```

To see the normalization, decompose the physical $`\lambda`$ sector across $`B\otimes E`$. For each compatible pair of labels and each choice of their two multiplicity indices, choose orthogonal isometric embeddings of $`U_\lambda`$ into the two rotation factors. All such embeddings form a multiplicity basis for the $`\lambda`$ sector. For our particular $`(\beta,\mu)`$ there is just one rotation embedding

```math
C:U_\lambda\longrightarrow U_\beta\otimes U_\mu ,
```

up to phase, because contracting its last factor identifies the space of intertwiners with that from $`U_\lambda\otimes U_\mu^*`$ to $`U_\beta`$. Call the reshaped map $`R`$. Schur's lemma makes $`RR^\dagger`$ scalar. Reshaping preserves the sum of squared entries, so

```math
RR^\dagger=(h_\lambda/h_\beta)I_{U_\beta}.
```

Hence $`R^\dagger R`$ equals that scalar times the projector onto the component being tested. For a fixed erased multiplicity index, summing over the $`f_\beta`$ survivor copies and using the averaged coefficient weight $`1/f_\lambda`$ gives the eigenvalue

```math
\frac{f_\beta h_\lambda}{f_\lambda h_\beta}
=\frac{A_s(\beta)}{A_n(\lambda)}
```

of $`\bar G`$ on this component. Embeddings with other survivor labels vanish there by inequivalence. This proves the claim. Using only the ratio of multiplicities would omit the normalization of the rotation spaces.

## 4. Normalize by a singlet

Let $`\rho=(q,\ldots,q)`$, and for $`\mu_1\le q`$ let $`\gamma=\rho-(\mu_d,\ldots,\mu_1)`$. Use weights

```math
Q(\mu)=h_\mu f_\mu\frac{A_S(\gamma)}{A_N(\rho)}
=\frac{f_\mu f_\gamma}{f_\rho},
```

and set the other weights to zero. Here $`h_\rho=1`$ and $`h_\gamma=h_\mu`$. These weights sum to one. In a block of $`N`$ qudits, the multiplicity of the determinant power $`\rho`$ equals the dimension of its invariant space under $`SU(d)`$. Across the cut, each erased representation pairs to a singlet exactly once with its dual, whose unique label at size $`S`$ is $`\gamma`$ when it exists. Summing the multiplicity products gives $`f_\rho`$.

Going from the singlet to $`\lambda`$ adds $`k`$ boxes to the first row of both the total and the tested survivor label. Divide the bound from step 3 by the singlet ratio. All other rows cancel. We obtain the finite inequality

```math
p\le \mathbb E_Q
\prod_{i=1}^k
\frac{S+i}{N+i}
\frac{q+d-1+i}{q+d-1+i-\mu_d}.
```

## 5. Take the stated limit

The shortest row satisfies $`\mu_d\le t/d`$. At $`q=d`$, $`t=\lfloor(d^2+k)/4\rfloor`$ and $`k=\lfloor d^{1/3}\rfloor`$, uniformly in $`i=1,\ldots,k`$ the first fraction tends to $`3/4`$. The second fraction is at most $`8/7+o(1)`$, since the subtraction in its denominator is at most $`d/4+o(d)`$ from a numerator of $`2d+o(d)`$. Each factor is thus bounded by $`6/7+o(1)`$. There are increasingly many factors, so the whole product tends to zero. This is an upper bound on success. Its exponential base need not be tight.

[Next, the phase code](phase-code.md) · [Overview](README.md) · [Direct matrix checks](../verification/README.md)
