# One pulse, many physical weights

A common pulse can give the same phase to strings of several different weights. Can a decoder exploit this freedom and still return the **entire** register exactly? We give a filter that attains the common mass of two count distributions. The distinction from the [diagonal group construction](phase-code.md) is that a single column now contributes at several survivor weights.

## The qubit experiment

Let $`K`$ count **all** logical qubits. One is active and $`K-1`$ are passive. Take $`t=\lfloor\alpha n\rfloor`$ with $`0\lt\alpha\lt1/2`$, $`s=n-t`$, and even $`m`$ with $`m/\sqrt n\to c\in(0,\infty)`$. For the excitation count $`W`$, impose

```math
e^{2\pi i W/m}V=e^{2\pi i b/m}V(Z\otimes I).
```

The construction takes $`b=0`$. Keep the [exact acceptance criterion](filter.md), with an isometry, a receiver who learns only the lost positions, no bypass and one success probability per cut for all reference-extended inputs. No other rotations are required.

**Result.** Whenever $`d_n=n-2t-K\to\infty`$, the optimal minimum success converges to the common mass of two period-$`c`$ wrapped normals of variance $`(1-\alpha)/(4\alpha)`$ before wrapping, separated by half a period. In particular, $`t=\lfloor n/4\rfloor`$, $`K=1+t`$ and $`c=3`$ give **0.754232726609381…**. The gap condition is sufficient. We make no claim at bounded gap or about efficient synthesis.

[Transversal Phase Resolution](https://github.com/GoGoKo699/Transversal-Phase-Resolution) gives the [sampling and mixture estimates](https://github.com/GoGoKo699/Transversal-Phase-Resolution/blob/56160a9a9f9eaa58b4f1a39fb35daaf6e59f3cc0/science/proof.md) and develops the common-mass converse and evaluation. Here we prove the operator bound needed for attainment.

## A coherent encoder

Choose a window $`|w-n/2|\le H`$ with $`H/\sqrt n\to\infty`$ and $`H=o(n)`$. Below we specify its width for each load. Let $`W_i`$ be the weights in this window congruent to $`im/2`$ modulo $`m`$, for $`i=0,1`$. Write $`J_i=|W_i|`$, $`P=2^{K-1}`$ and $`D_w=\binom nw`$.

For each such weight independently draw a $`D_w\times P`$ array $`Y_w`$ of centered circular complex Gaussians of variance $`1/D_w`$. Set $`R_w=(Y_w^\dagger Y_w)^{-1/2}`$. Embed its rows in the weight-$`w`$ space. With $`v`$ any passive vector use

```math
V(|i\rangle\otimes v)
=J_i^{-1/2}\sum_{w\in W_i}Y_wR_w v .
```

Each sector is isometric before the equal-amplitude weighting. Orthogonal weight spaces ensure the isometry and the residue condition gives the gate. All $`D_w=2^{n-o(n)}`$, so the polar inverses exist almost surely for large $`n`$.

## Split the rows and keep the columns

Fix a cut and write $`T`$ for the survivor matrix of the [exact criterion](filter.md). Its columns are indexed by active label $`i`$, passive basis index $`a`$ and lost string $`e`$. Put $`j=|e|`$. There are $`M_r=\binom sr`$ rows of survivor weight $`r`$. In these rows a column uses just one sector, $`w=r+j`$. It is zero unless $`w\in W_i`$.

For a row block $`T_r`$ first omit the polar factors. Every entry in a present column comes from a distinct pair of physical string and logical basis index. Whitening each such column by its standard deviation gives an independent standard Gaussian array. The raw mean Gram is diagonal, with entry

```math
B_r(i,a,e)=
\begin{cases}
M_r/(J_i D_{r+j}) & r+j\in W_i,\\
0 & \text{otherwise}.
\end{cases}
```

The exact number of present columns is

```math
L_r=P\sum_{i=0}^1\sum_{w\in W_i}\binom t{w-r},
```

with infeasible binomials zero. This counts **every** passive coordinate and includes erased strings that later receive zero filter weight.

**At the specified quarter load** we may take $`H=\lfloor n^{2/3}\rfloor`$. Any occupied row block has $`r/s`$ between $`1/3-o(1)`$ and $`2/3+o(1)`$. With binary entropy $`h_2`$,

```math
\begin{aligned}
\log_2 M_r &\ge \tfrac34 h_2(1/3)n-o(n),\\
\log_2 L_r &\le 1+2t.
\end{aligned}
```

The first coefficient is about 0.68872 and the second tends to 0.5. Even the extreme lost strings fit. Use all occupied rows and all erased strings here.

**For the general load** use $`a_n=\min(d_n^{1/4},n^{1/10})`$ and $`H=\lfloor a_n\sqrt n\rfloor`$. Retain strings with $`|j-t/2|\le H`$ in the filter. Every contributing row for such a string satisfies $`|r-s/2|\le2H`$. Test this whole row band. There are $`O(a_n)`$ allowed weights because $`m/\sqrt n\to c\gt0`$. Stirling's formula near the center and the maximum binomial coefficient give, for a fixed constant $`C`$,

```math
\begin{aligned}
M_r &\ge 2^s e^{-C a_n^2}/(C\sqrt n),\\
L_r &\le C a_n 2^{K+t}/\sqrt n .
\end{aligned}
```

Indeed the entropy deficit in the row count is bounded by a constant times $`(r-s/2)^2/s`$. Counting only compatible weights in each row block recovers the same square-root prefactor on both sides. No restriction to retained strings was used in $`L_r`$.

## A simultaneous relative bound

Use $`u=1/n`$ for the quarter-load proof or $`u=1/a_n`$ in the general case. Uniformly on the tested nonempty blocks, $`L_r/(M_ru^2)\to0`$. In the second case the ratio is at most

```math
C^2a_n^3\exp(Ca_n^2-d_n\ln2)=o(1).
```

The [Gaussian net estimate](phase-code.md#4-control-all-coherences-then-normalize) bounds each whitened relative error above $`u`$ in operator norm by probability at most $`2\exp(2L_r\ln9-M_ru^2/16)`$. Apply the same test to each encoder array with dimensions $`D_w,P`$. The negative terms grow exponentially in $`n`$ and dominate the positive terms. A union bound over at most $`2^n(s+1)+n+1`$ tests gives a single passing realization.

Undo the whitening. The raw block Gram dominates $`(1-u)B_r`$, writing $`B_r`$ also for its diagonal matrix. For fixed $`r,i,e`$ the polar correction acts only on the passive indices by $`R_{r+j}`$. It commutes with this block's diagonal mean and has squared least singular value at least $`1/(1+u)`$ by the encoder tests. Congruence gives

```math
T_r^\dagger T_r\succeq \gamma B_r,
\qquad \gamma=(1-u)/(1+u).
```

Extend by zeros for absent columns. **Sum these inequalities on the same domain.** The rows are orthogonal blocks, while a column can recur with a different polar correction in each one. Thus $`T^\dagger T=\sum_r T_r^\dagger T_r`$. Untested rows contribute positive semidefinite matrices. Deleting rejected columns before this step would leave their cross terms uncontrolled.

## One physical success flag

Write the two count mixtures as

```math
p_i(j)=\frac{1}{J_i}\sum_{w\in W_i}
\frac{\binom tj\binom s{w-j}}{D_w}.
```

For a retained string the sum of the tested diagonal entries is $`p_i(j)/\binom tj`$. Choose a diagonal $`X`$ on the lost-string index with

```math
X_{ee}=\gamma\frac{\min\{p_0(j),p_1(j)\}}{\binom tj}
```

on retained strings and zero elsewhere. This takes the minimum **after** summing over weights. The full inequality $`T^\dagger T\succeq I_{2^K}\otimes X`$ now holds. Apply the contraction $`(I\otimes\sqrt X)T^+`$ to the survivors and discard the auxiliary output on success. The decoder never receives $`e`$, $`j`$ or $`w`$. The accepted map is exactly $`(\mathrm{Tr}\,X)\,\mathrm{id}`$.

In the general case the rejected mass is $`O(a_n^{-2})`$ under either mixture. Each conditional count has variance $`O(n)`$ and mean within $`(t/n)H`$ of $`t/2`$, so Chebyshev suffices. Consequently every cut attains the mixture common mass up to $`o(1)`$.

For the converse, a feasible $`X`$ has diagonal dominated by both erased-string laws for a fixed passive input. Averaging over locations and keeping just the lost count bounds the success by a common subdistribution of two hypergeometric mixtures. Equalizing their sampling variance and wrapping gives the upper bound. For the flat windows above, the lattice approximation in the [mixture calculation](https://github.com/GoGoKo699/Transversal-Phase-Resolution/blob/56160a9a9f9eaa58b4f1a39fb35daaf6e59f3cc0/science/proof.md#evaluating-the-mixtures) has vanishing total absolute error. The minimum is Lipschitz in the two probabilities, so its period average gives exactly the same bound in the limit.

[Finite decoder check](../verification/README.md) · [Scientific overview](README.md) · [Main page](../README.md)
