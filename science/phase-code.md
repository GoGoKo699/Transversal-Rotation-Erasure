# One phase-covariant code for every loss pattern

A diagonal rotation attaches the same phase to all basis strings with the same counts. We use those large equal-phase spaces to spread the information. The key is to reverse the code **coherently across counts** when the decoder announces success.

Use $`q=d`$, $`N=dq`$, $`S=N-t`$ and $`s=n-t`$ as in the [rotation proof](rotation-bound.md). Write $`\mathbf 1`$ for the vector of $`d`$ ones. For an occupation vector $`a`$ summing to $`m`$, the number of strings of that type is

```math
M_m(a)=\frac{m!}{\prod_i a_i!}.
```

Set it to zero for any negative coordinate. All logarithms are natural.

## 1. Encode without measuring a type

For each active type $`\ell`$ of size $`k`$, the logical subspace contains all active strings of that type and the entire passive register. Its dimension is $`d^r M_k(\ell)`$. Embed it by an independently chosen Haar isometry into the physical type $`q\mathbf 1+\ell`$, of dimension $`M_n(q\mathbf 1+\ell)`$. Take the direct sum, preserving superpositions. Each extra copy of every level contributes a determinant, so the code intertwines all diagonal rotations of determinant one.

To analyze this choice, first fill each rectangular array with independent standard complex Gaussians divided by the square root of its row count. Call the resulting array $`W_\ell`$. Right multiplication by $`(W_\ell^\dagger W_\ell)^{-1/2}`$ makes it the required isometry. The dimension surplus needed here is proved below.

Fix a cut. An erased string of type $`w`$ and a logical basis index of type $`\ell`$ yield the survivor type

```math
b=q\mathbf 1+\ell-w .
```

Group the columns of the [synthesis matrix](filter.md) by $`b`$. For any valid $`b`$ the corresponding block has $`M_s(b)`$ rows. Before right normalization its entries are independent: each entry uses a different logical basis index or a different complete physical string. Column variances are $`1/M_n(q\mathbf 1+\ell)`$. Infeasible types yield zero columns. The mean Gram entries on the diagonal of the block are

```math
m_{\ell,w}=\frac{M_s(q\mathbf 1+\ell-w)}
{M_n(q\mathbf 1+\ell)} .
```

The next step ensures a relative lower bound for the actual matrix, including the off-diagonal entries.

## 2. Keep a high-probability band

As a counting device draw a sample of $`t`$ positions from a balanced population of $`N`$ with $`q`$ of each level. Its count law is

```math
H(w)=\frac{M_t(w)M_S(q\mathbf 1-w)}{M_N(q\mathbf 1)} .
```

Let $`\mathcal W`$ contain the types satisfying

```math
\max_i |w_i-t/d|\le 3\sqrt{d\ln d}.
```

Each $`w_i`$ also has the law of the number of marked labels in a sample of $`d`$ from $`N`$ with $`t`$ marked. Hoeffding's sampling-without-replacement inequality and a union bound give $`H(\mathcal W^c)\le 2d^{-17}`$. For large $`d`$, these types have every coordinate below $`q`$. The population is a device for summing filter weights. The receiver neither samples nor sees lost counts.

## 3. Check the size of the entire block

Call a survivor type relevant if at least one column in it has $`w\in\mathcal W`$. Then

```math
\max_i |b_i-s/d|\le 3\sqrt{d\ln d}+k .
```

For any type of size $`m`$, with $`u_i=1/d`$ and $`p_i=a_i/m`$,

```math
\begin{aligned}
M_m(a)&\ge (m+1)^{-d}d^m e^{-mD(p\|u)},\\
mD(p\|u)&\le\sum_i\frac{(a_i-m/d)^2}{m/d}.
\end{aligned}
```

For the first inequality, sample independently from $`p`$. The type $`a`$ is a most likely type, as the multinomial ratio for moving a unit from an excess coordinate toward a deficit is at least one. There are at most $`(m+1)^d`$ types. Divide its probability by the common string probability. The second inequality follows from $`\ln z\le z-1`$ in relative entropy.

Since $`s/d`$ is of order $`d`$, each relevant block has at least $`d^{s-O(d)}`$ rows. Even counting **all** columns, including those associated with rejected types in the same block, gives at most

```math
d^{k+r+t}=d^{s-\lceil d\ln d\rceil}.
```

This leaves a diverging dimension ratio. Likewise each raw encoder has at least $`d^{n-O(d)}`$ rows by the type bound, since each count differs from $`n/d`$ by at most $`k`$. Its columns number at most $`d^{k+r}`$.

## 4. Control all coherences, then normalize

Let $`Z`$ have $`m`$ rows and $`l`$ columns of independent standard complex Gaussians, with unit second moment. For $`0\lt u\lt1`$,

```math
\Pr\!\left(\left\|Z^\dagger Z/m-I\right\|\gt u\right)
\le 2\exp(2l\ln9-mu^2/16).
```

For a fixed unit vector the squared norm after applying $`Z`$ is a sum of $`m`$ independent mean-one exponentials. Their moment generating function $`(1-z)^{-1}`$ gives a two-sided relative tail at $`u/2`$ bounded by $`2\exp(-mu^2/16)`$. Cover the unit sphere in real dimension $`2l`$ by a quarter-net with at most $`9^{2l}`$ points, using disjoint balls of radius one eighth. For a Hermitian matrix the largest absolute quadratic form on this net is at least half its norm, by approximating an extremizing unit vector. This proves the estimate.

Whiten the columns of each raw block by dividing by their standard deviations. Apply the bound with $`u=1/d`$ to all relevant blocks for all cuts, and also to the standardized encoder arrays. There are at most $`2^n(s+1)^d+(k+1)^d`$ tests. In each test $`l/m=o(d^{-2})`$ and $`m`$ grows at least exponentially in $`d^2`$. The union bound tends to zero, with no independence between cuts needed.

Choose a realization passing all tests. Undoing the whitening gives the raw block Gram matrix at least $`1-u`$ times its diagonal mean. The polar normalization mixes only logical indices of the same type at fixed erased string. Thus it stays in the block and commutes with that diagonal mean. Its smallest singular value is at least $`(1+u)^{-1/2}`$ by the encoder tests. After normalization the relative lower bound holds with factor

```math
c_d=(1-u)/(1+u).
```

## 5. Decode on the reported cut

Use an $`X`$ diagonal in erased strings. For strings of retained type $`w`$ choose the common diagonal entry $`c_d\min_\ell m_{\ell,w}`$. Use zero otherwise. Every relevant block satisfies the full Gram inequality. In other blocks the required lower bound is zero and different survivor types have orthogonal ranges. Apply the [contraction](filter.md) built from this $`X`$ and the actual normalized code.

For retained $`w`$, the minimum can be evaluated exactly. Apart from a common factor the ratio $`m_{\ell,w}`$ is a product over coordinates of falling factorials

```math
\prod_j\prod_{a=0}^{w_j-1}(q+\ell_j-a).
```

Its logarithm is concave in $`\ell`$ on the simplex, so its minimum occurs at a vertex. Putting all $`k`$ increments in one coordinate multiplies that coordinate's unshifted product by $`\prod_{i=1}^k(q+i)/(q+i-w_j)`$. This multiplier is smallest for the smallest count $`w_{\min}`$. Summing over erased strings and dividing by the balanced weights gives

```math
\mathrm{Tr}\,X
=c_d\,\mathbb E_H\!\left[
\mathbf 1_{\mathcal W}
\prod_{i=1}^k
\frac{S+i}{N+i}\,
\frac{q+i}{q+i-w_{\min}}
\right].
```

On $`\mathcal W`$, each product factor is at least $`1-O(\sqrt{\ln d/d}+k/d)`$, uniformly. Indeed the first fraction is $`1-t/N+O(k/N)`$, while the reciprocal of the second is $`1-t/N+O(\sqrt{\ln d/d}+k/d)`$ and is bounded away from zero. Multiplying the error bound by $`k=\lfloor d^{1/3}\rfloor`$ gives $`o(1)`$. The retained probability and $`c_d`$ both tend to one. Hence so does the accepted probability, simultaneously on every cut.

[Interpretation](meaning.md) · [Overview](README.md) · [Checks](../verification/README.md)
