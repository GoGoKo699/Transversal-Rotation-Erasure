# Experiment and separation theorem

## One operation repeated across the block

Take a logical register $`L=A\otimes P`$ of $`k+r`$ qudits, each of dimension $`d`$. The active part $`A`$ contains $`k`$ qudits. The passive part $`P`$ contains $`r`$ qudits of equally unknown data. The input can be entangled across these parts and with a reference. One isometry $`V:L\to(\mathbb C^d)^{\otimes n}`$ obeys

```math
U^{\otimes n}V=V(U^{\otimes k}\otimes I_P)
\qquad (U\in H).
```

We compare the group of diagonal unitaries of determinant one in a specified basis with the full group $`SU(d)`$. In each case a *single common* $`U`$ acts on all active systems. The relation concerns the encoding itself. No unknown rotation needs to be inferred or undone. It is enough to analyze recovery for the identity pulse, since the rotated data are another possible input.

## Loss and acceptance

An arbitrary set $`E`$ of $`t`$ positions is lost. Only the receiver learns the positions. For each such set the receiver may perform a joint quantum instrument on the survivors $`B`$. Its accepted branch is completely positive and trace nonincreasing, with

```math
\mathcal R_E^{\mathrm{acc}}
\bigl(\mathrm{Tr}_E(V\rho V^\dagger)\bigr)=p_E\rho
```

as a linear identity. This condition includes arbitrary external references. The other branch declares failure. All attempts count. Define

```math
p_H^\star=\sup_{V,\,\{\mathcal R_E\}}
\min_{|E|=t}p_E .
```

No other system travels around the loss, no preshared entanglement is supplied and there is no feedback. The parties may agree on their code in advance. All decoding operations are allowed regardless of symmetry.

## Theorem

For integers $`d`$ tending to infinity use

```math
\begin{aligned}
k&=\lfloor d^{1/3}\rfloor,\qquad n=d^2+k,\\
t&=\lfloor n/4\rfloor,\qquad
k+r=n-2t-\lceil d\ln d\rceil .
\end{aligned}
```

For all sufficiently large $`d`$ the passive size is nonnegative. With the rate measured in qudits per physical qudit, $`(k+r)/n\to 1/2`$. On this same sequence of parameters,

```math
p_{\mathrm{diag}}^\star\longrightarrow1,
\qquad
p_{SU(d)}^\star\le (6/7+o(1))^k\longrightarrow0.
```

The [rotation proof](rotation-bound.md) applies to every eligible isometry. The [phase proof](phase-code.md) gives one isometry and a family of contractions meeting the lower bound. The comparison uses a single joint limit. It does not assert a result at every possible load approaching one half.

## Full covariance is feasible at this rate

The small success bound would have little meaning if no full-rotation encoder existed. Here is an explicit dimension check. In the Schur–Weyl decomposition, a representation of $`k`$ qudits labelled by a partition $`\eta`$ occurs on the physical side under the partition $`\lambda=\eta+d\mathbf 1`$, padding to $`d`$ rows. Adding full columns of height $`d`$ changes only a determinant power, trivial on $`SU(d)`$.

Each hook of $`\lambda`$ has length at most $`2d+k`$. Its multiplicity $`f_\lambda`$ therefore satisfies

```math
f_\lambda\ge\frac{n!}{(3d)^n}
\ge\left(\frac{n}{3ed}\right)^n
=d^{n-o(n)} .
```

Even the whole logical dimension is only $`d^{k+r}=d^{n/2+o(n)}`$. Embed each logical multiplicity space isometrically in the corresponding physical one and use the identity between the equal rotation representations. Their direct sum is an admissible encoder.

[Next, the exact recovery condition](filter.md) · [Overview](README.md) · [Representation formulas](../learning/bridge.md)
