# Recovering a register that must rotate

Imagine using the same pulse on every carrier to rotate a selected portion of encoded data. A phase pulse in one prescribed basis amounts to bookkeeping for occupations. Changing the basis also requires the code to preserve how different occupations transform into one another. A decoder can use a success flag, but a successful run must implement one channel on all the data.

| Question | Answer |
| --- | --- |
| What does the pulse implement, and which errors count? | [Experiment and theorem](model.md) |
| How can a decoder certify an exact successful run without seeing what was erased? | [A contraction on the survivors](filter.md) |
| Why is a single rotating component enough to bound every code? | [Permutation averaging and the extremal rotation](rotation-bound.md) |
| How can phases work at the same load and loss? | [One code for every erasure pattern](phase-code.md) |
| Where does the extra cost enter? | [Comparing the two factors](meaning.md) |
| How does a single pulse work at fixed qubit dimension? | [Repeated columns and the common mass](pulse.md) |

Both arguments use the same positive matrix inequality. In one direction it survives averaging and constrains every code. In the other direction it constructs a physical decoder. The [small example](../learning/README.md) distinguishes an averaged constraint from an achievable probability for a particular code.

[Main page](../README.md) · [Sources](../references/README.md) · [Checks](../verification/README.md)
