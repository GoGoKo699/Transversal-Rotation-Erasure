# Six qubits and a missing factor

Consider a small illustration with two active qubits, four extra physical qubits, no passive data and two erasures. The receiver knows which two qubits disappeared. We will compute two quantities used in the proofs. These numbers illustrate the averaging step and the phase filter before its concentration discount. Neither number certifies that a particular six-qubit code attains it.

## Full rotations

Take a symmetric two-qubit input, so it transforms as spin one. A concrete embedding tensors it with two singlet pairs. Averaging over positions spreads this input over the nine equivalent spin-one copies in six qubits. One way to count these is to subtract the number of magnetic-weight-two states from the number of magnetic-weight-one states, giving $`15-6=9`$. The rotation itself has dimension three, so the multiplicity per component is $`9/3=3`$.

Two erased qubits can form a triplet or a singlet. In the triplet case the joint input and lost dual contain spin two. Four surviving qubits have only one spin-two copy, with five components. The [averaged Gram bound](../science/rotation-bound.md) therefore allows a weight of at most $`(1/5)/3=1/15`$ for each erased triplet component. In the singlet case the required spin is one, which has three copies on four qubits. The weight is at most $`(3/3)/3=1/3`$.

```math
p\le 3\cdot\frac1{15}+1\cdot\frac13=\frac8{15}.
```

Counting copies alone would give $`1/9`$ for the first component. The [matrix test](../verification/README.md) distinguishes those answers using only the original qubit amplitudes and swaps.

## Diagonal phases

Now count the strings of an encoding with two extra zeros and two extra ones. The two active qubits can have zero, one or two ones. The physical block then has two, three or four ones respectively. For a specific erased string containing $`j`$ ones, the fraction of each type left compatible with that string is

```math
\frac{\binom{4}{a-j}}{\binom{6}{a}},
\qquad a=2,3,4.
```

| Erased string | Two ones initially | Three | Four | Smallest |
| --- | --- | --- | --- | --- |
| 00 | 6/15 | 4/20 | 1/15 | 1/15 |
| 01 or 10 | 4/15 | 6/20 | 4/15 | 4/15 |
| 11 | 1/15 | 4/20 | 6/15 | 1/15 |

There are two strings in the middle row. Summing their individual minima gives $`10/15`$. This arithmetic counts weights in a **mean** Gram matrix. Real encoders can have off-diagonal terms. To guarantee exact success the receiver needs the [matrix inequality](../science/filter.md), which the [large-block proof](../science/phase-code.md) enforces with a small discount.

## Why the receiver cannot simply measure the counts

Send a superposition of 00 and 11. A record distinguishing the two inputs would let the environment learn which term was sent, destroying the relative phase. The physical decoder instead computes a single linear contraction from the code and the loss positions. Its auxiliary output may carry information about the lost string so long as that information is independent of the logical state. The only outcome required by the receiver is success or failure.

[Textbook bridge](bridge.md) · [30 milestones](milestones.md) · [Science](../science/README.md) · [Main page](../README.md)
