# From two dimension formulas to a recovery probability

Use Pavel Etingof, Oleg Golberg, Sebastian Hensel, Tiankai Liu, Alex Schwendner, Dmitry Vaintrob and Elena Yudovina, [*Introduction to representation theory*](https://math.mit.edu/~etingof/representationtheorybook.pdf), in the author-hosted book version with the hook formula in §5.17. Section and theorem numbers below refer to that PDF.

## A short path through the book

| Source | Read for | Application here |
| --- | --- | --- |
| §§2.3, 2.11 and 2.14 | An intertwiner, a tensor product and a dual | Contracting a lost output with a bra makes its symmetry action dual |
| §5.17, Eq. (5.17.1) | The dimension of a permutation representation | Count independent copies of a given rotation |
| §§5.18–5.19, especially Theorem 5.18.4 | Two commuting actions on the same tensor power | Averaging over positions randomizes only the permutation factor |
| §5.22, Theorem 5.22.1 and Proposition 5.22.2 | The rotation dimension and a full column of a Young diagram | A determinant twist lets the same active register fit into more physical sites |
| §5.23 | Integer highest weights | Detect a component that cannot occur on the survivors |

In the book, $`N=\dim V`$ becomes our level count $`d`$. The book's $`V_\lambda`$ is our permutation space $`M_\lambda`$. Its $`L_\lambda`$ is our rotation space $`U_\lambda`$. We restrict polynomial representations of the complex general linear group to unitary matrices. The same irreducibility follows since the skew-Hermitian generators span the complex matrix algebra as a complex Lie algebra. On restriction to determinant-one unitaries, the central scalar direction disappears. Only labels differing by full determinant columns can become equal.

## An algebraic cancellation with an operational effect

Set $`l_i=\lambda_i+d-i`$ for a diagram of size $`m`$. The two formulas are

```math
f_\lambda=m!\frac{\prod_{i\lt j}(l_i-l_j)}{\prod_i l_i!},
\qquad
h_\lambda=\prod_{i\lt j}\frac{l_i-l_j}{j-i}.
```

Dividing cancels the dependence on pairwise spacings. The remaining factorials retain the shift $`d-i`$. For example at $`d=3`$, adding a box to the first row uses the old length plus **three** in the new denominator. An ordinary multinomial coefficient would use the old count plus **one**.

Why divide? When we reassign the erased output of an embedding to the input side of a matrix, its sum of squared matrix elements stays fixed. The number of rotation components on the new output side changes. [Step 3 of the bound](../science/rotation-bound.md) computes that normalization. Counting only how often a rotation occurs gives the wrong recovery probability.

## The quantum-information step

A trace-decreasing accepted branch has several Kraus operators. If the entire accepted channel is a scalar multiple of the identity channel, all composite Kraus operators must be scalar multiples of the same identity matrix. This imposes a single matrix inequality, even on coherences between different rotation sectors. The [decoder derivation](../science/filter.md) supplies this link, and the [phase construction](../science/phase-code.md) supplies the random-matrix concentration argument. The book is the entry to the symmetry calculation.

## Following a single pulse through a quantum instrument

For the [qubit calculation](../science/pulse.md) use Mark M. Wilde, [*From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445), arXiv:1106.1445v8, §§4.6 and 5.3. The two outcomes of Definition 4.6.10 in this application are acceptance and failure. Recording a Kraus index coherently lets us stack the accepted operators into one contraction. Its output index is accessible workspace. The erased input to the Gram calculation is only a mathematical index.

Try the two words in the [filter example](../science/filter.md). Retaining just the first erased basis value gives a Gram matrix equal to half the identity. Putting the other value back gives a null direction with a nonzero first coordinate. A contraction must preserve this zero. Compare §§9.1–9.2 of Wilde to see why identical classical probabilities in one basis can coexist with perfectly distinguishable quantum states. The [finite test](../verification/pulse.py) checks the same obstruction before it constructs a working filter.

[Six-qubit example](README.md) · [Milestones](milestones.md) · [Science](../science/README.md)
