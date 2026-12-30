# Thirty milestones for a memory that rotates

The first twelve milestones assemble the language of conditional recovery and the two symmetries. The remaining eighteen connect a finite upper bound to a code that reverses the conclusion under weaker symmetry. Each question names the earlier ideas it uses. Section numbers refer to the [book and notation bridge](bridge.md).

## Background and preliminaries

1. **M01 · What is one physical level?** Start with a $`d`$-state system. Distinguish the dimension of each carrier from the number of carriers in the [experiment](../science/model.md).
2. **M02 · What does a common pulse do?** From M01, compare a diagonal matrix with a change of basis. A tensor power uses the same pulse repeatedly [on one block](../science/model.md).
3. **M03 · Which data rotate?** Using M02 and §2.11, separate active and passive tensor factors. The [isometry relation](../science/model.md) still allows entanglement between them.
4. **M04 · Who learns the loss positions?** Use M03 to place an erasure after encoding. Measured positions can select a [recovery map](../science/model.md) even though the code must be chosen first.
5. **M05 · What does exact success require?** From M04 and [Wilde §4.6](bridge.md) distinguish an announced success probability from conditional fidelity. Explain why [one linear identity](../science/filter.md) includes a reference.
6. **M06 · Where do the matrix columns come from?** From M04–M05 and §2.14, turn the lost output into a dual index. Interpret the columns of [the synthesis matrix](../science/filter.md) as survivor amplitudes.
7. **M07 · Why keep the off-diagonal entries?** From M06, compare equal count distributions with orthogonal erased states in the [two-word counterexample](../science/filter.md).
8. **M08 · How do phases label a string?** From M02–M03 group strings with identical occupations. Their number sets the [room for an encoding](../science/phase-code.md).
9. **M09 · How do all rotations label a block?** From M02 and §§5.18–5.19 identify the two commuting actions in the [Schur decomposition](bridge.md).
10. **M10 · What are the two dimensions?** From M09 and §§5.17, 5.22 compute a multiplicity and a rotation dimension. Track the shifted factorials in [their ratio](bridge.md).
11. **M11 · When can two sizes carry the same rotation?** From M09–M10 and §5.22 explain determinant columns and the [feasibility of the full encoder](../science/model.md).
12. **M12 · How does an erasure interact with symmetry?** Combine M05–M11. A lost bra reverses the rotation action while its position is known. State the [common recovery condition](../science/filter.md) in either decomposition.

## Narrative and innovation

13. **M13 · Can a successful decoder be built from an inequality?** From M12, define the contraction on the range of the synthesis matrix and complete its [failure outcome](../science/filter.md).
14. **M14 · Which small input subspace must also work?** From M11–M13 restrict to symmetric active data and fix the passive state. Identify the [unique physical label](../science/rotation-bound.md).
15. **M15 · What survives averaging the cut?** From M14 and §2.3 apply Schur's lemma to permutation multiplicities. Preserve the direction of the [worst-pattern bound](../science/rotation-bound.md).
16. **M16 · Why one scalar per erased diagram?** From M09 and M15 use invariance under both rotations and permutations to simplify the [accepted matrix](../science/rotation-bound.md).
17. **M17 · Which component tests this scalar?** From M12 and M16 add the highest weight of the erased dual to the logical weight. Use §5.23 to see why a [negative row](../science/rotation-bound.md) forbids recovery there.
18. **M18 · How is the embedding normalized?** From M10 and M17 compare squared matrix entries before and after moving a tensor index. Recover the [rotation dimension ratio](../science/rotation-bound.md).
19. **M19 · How much does the ratio matter?** From M18 inspect the symmetric erased pair in the [six-qubit example](README.md). Detect the different answer obtained from permutation counts alone.
20. **M20 · Why introduce a smaller singlet block?** From M11 and M18 pair every diagram to its dual. The [complement identity](../science/rotation-bound.md) normalizes a distribution for comparison.
21. **M21 · Which factor survives at large dimension?** From M20 cancel unchanged rows and bound the shortest one by the average. Explain the [vanishing upper bound](../science/rotation-bound.md).
22. **M22 · Can phases hide the logical counts?** From M08 and M13 choose independent isometries with balanced extra levels. Retain [superpositions of types](../science/phase-code.md).
23. **M23 · What does a survivor block contain?** From M22 group by survivor counts. Explain why a [single block](../science/phase-code.md) can have many logical and erased types. For [one finite pulse](../science/pulse.md), trace the same column through several row blocks.
24. **M24 · Why use a hypergeometric sample?** From M20 and M23 compare the two balanced populations. Derive the [band of retained counts](../science/phase-code.md) without assuming random loss positions.
25. **M25 · Is there room for every column?** From M23–M24 compare the entropy of a survivor type with the full logical and erased dimensions. Locate the [rate backoff](../science/phase-code.md). For qubits, count compatible weights including rejected strings in [each block](../science/pulse.md).
26. **M26 · How can one code cover every cut?** From M25 use the Gaussian tail, finite net and union bound in the [matrix estimate](../science/phase-code.md).
27. **M27 · Does normalization disturb the estimate?** From M22 and M26 track the polar factor within each type and its commutation with the [diagonal mean](../science/phase-code.md).
28. **M28 · Which logical type gives the smallest weight?** From M24 and M27 minimize a concave logarithm at a vertex. Convert the answer to [one accepted filter](../science/phase-code.md). Explain why [repeated columns](../science/pulse.md) require summation before minimization.
29. **M29 · Can a small loss per factor accumulate?** From M21 and M28 multiply the uniform per-factor error by the number of active systems and [compare both limits](../science/meaning.md).
30. **M30 · What has the comparison established?** From M13–M29 explain the role of noncommuting rotations, contrast the [fixed-qubit result](../science/pulse.md) with the growing-level separation and say why [a high rate and exact success](../science/meaning.md) leave implementation complexity open.

[Learning entry](README.md) · [Main theorem](../science/model.md) · [Verification](../verification/README.md)
