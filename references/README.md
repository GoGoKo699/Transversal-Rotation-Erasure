# Related work and attribution

## Exact and approximate recovery

[Faist et al.](https://doi.org/10.1103/PhysRevX.10.041018) give quantitative constraints for continuous symmetries and approximate error correction. [Yang et al.](https://arxiv.org/abs/2007.09154) construct approximate covariant codes with bounded reference frames. The possibility of rejecting a run changes the question. An accepted map here must preserve every reference exactly. A tiny error in a deterministic channel alone cannot imply positive conclusive success. For instance, if its Kraus list includes nonzero multiples of both identity and a nonscalar unitary on the logical system, every putative accepting Kraus operator must be scalar and its product with that unitary must also be scalar, forcing zero.

[Kukulski, Pawela and Puchała](https://arxiv.org/abs/2206.05232), Theorem 1, establish a probabilistic version of the Knill–Laflamme conditions. [Alhejji et al.](https://arxiv.org/abs/2607.17319v2) study constraints on simultaneous recovery probabilities for different sets. Here the allowed encoding is an isometry with a specified continuous symmetry. The erasure fraction tends to one quarter.

## What the code inherits

- [Covariant Erasure Yield, exact recovery](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/8e461009759ff478ee8a844199c857bb4a66d876/science/exact_recovery.md) gives the Gram condition and pseudoinverse filter. Its [random construction](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/8e461009759ff478ee8a844199c857bb4a66d876/science/random_construction.md) uses a relative matrix estimate for a single logical qubit in adjacent charge sectors. We apply the criterion to a growing active register and arbitrary passive data, with all occupation types in the same decoder.
- [Reference-Free Erasure Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8319f38cc0e6a18e9b390dd3fec11fff932e5013/science/exact-heralded-erasure.md) pairs an erased diagram to its unique singlet complement and uses Schur multiplicity filters at fixed local dimension under independent erasures. We reuse that complement in the normalization. A singlet carries only trivial logical rotations. The active input here forces a different survivor representation to occur as well.
- [Kong and Liu](https://arxiv.org/pdf/2112.01498v2) and [Li et al.](https://arxiv.org/pdf/2309.16556v3), especially the latter's discussion of multiple erasures on page 7, develop random symmetric encodings with approximate recovery. Their single-erasure results for collective special-unitary symmetry are distinct from a worst-set guarantee for exact accepted runs under extensive loss. [Elovenkova, Hu and Yelin](https://arxiv.org/abs/2607.07607) study approximate covariant protection against local errors. [Sheng](https://arxiv.org/abs/2608.04953) treats charge leakage and the time to generate a phase-covariant code.

## The additional step

For an active symmetric input, the highest rotation in the product with the erased dual tests every common accepted weight. Its multiplicity **per rotation component** determines the obstruction. Comparing this finite expression to the singlet weight uncovers a dimension shift. The phase code avoids the shift, while retaining coherences among many types at the same total register size. This gives opposite limits for one fixed sequence of experiments.

The [book bridge](../learning/bridge.md) identifies the Schur–Weyl, hook and Weyl formulas used in the calculation. [Hoeffding's finite-population argument](https://doi.org/10.1080/01621459.1963.10500830), §6, supplies the concentration inequality for balanced sampling. The Gaussian net estimate is proved in the [phase construction](../science/phase-code.md). These comparisons describe the relevant models and ingredients, without claiming an exhaustive priority search.

## Finite pulse on qubits

[Transversal Phase Resolution](https://github.com/GoGoKo699/Transversal-Phase-Resolution/blob/56160a9a9f9eaa58b4f1a39fb35daaf6e59f3cc0/science/proof.md) derives the variance adjustment and the periodic lattice approximation for the deterministic Bell score. Its sampling facts also determine the common mass for exact heralding. The [new filter argument](../science/pulse.md) handles recurring columns and the full passive dimension. [Wilde](https://arxiv.org/abs/1106.1445v8), §§4.6, 5.3 and 9.1–9.2, supplies the channel and distinguishability background.

[Bibliography](references.bib) · [Science](../science/README.md) · [Main page](../README.md)
