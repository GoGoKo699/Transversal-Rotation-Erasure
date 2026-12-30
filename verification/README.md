# Finite checks

Run from the repository root using Python 3.10 or later and NumPy 1.24 or later. The script uses a fixed seed for one small code. It needs no network or external data.

```bash
python3 -m pip install "numpy>=1.24"
python3 -B verification/check.py
```

A successful run prints

```text
PASS: rotation sum, raw Gram spectra, phase minima and 28 physical cuts
```

## What each calculation checks

- **Finite rotation bound.** For nine level counts from two through ten, enumerate diagrams in the balanced rectangle. Exact rational arithmetic checks normalization, equality of the two [rotation sums](../science/rotation-bound.md) and the shortest-row bound.
- **An independent matrix calculation.** Tensor identity wires with fully antisymmetric blocks, average over ordered pairs of erased sites and project the erased pair onto its symmetric and antisymmetric spaces. Compare the lowest Gram eigenvalues in six small examples within absolute error $`10^{-10}`$. Include forbidden components with zero eigenvalue. For three levels, two active inputs and two antisymmetric blocks, the symmetric erased pair gives $`1/28`$. Replacing the ratio of normalized multiplicities by the bare ratio gives $`9/56`$, which the same check rejects.
- **Phase weights.** Enumerate all logical types for 36 parameter choices to check the minimum used by the [phase code](../science/phase-code.md). The [six-qubit example](../learning/README.md) is checked separately in both calculations.
- **Physical decoder.** A random eight-qubit encoder with two active and one passive logical qubits is tested for isometry and phase covariance. For each of the 28 pairs of erased sites, rescale the mean-weight filter directly by its actual norm to make a contraction. The matrix identity for all composite Kraus operators is checked to Frobenius error below $`10^{-10}`$, including off-diagonal logical indices. The success probability must be positive and at most one on each cut.

The last calculation uses a conservative finite-code normalization. It tests the exact [decoder algebra](../science/filter.md). The near-one lower bound uses the simultaneous concentration proof, which requires much larger systems. None of these finite computations establishes an asymptotic limit or determines the finite optimum.

## One pulse with repeated columns

Run `python3 -B verification/pulse.py` for the [qubit extension](../science/pulse.md). This [second script](pulse.py) uses 11 qubits, two passive qubits, m = 4 and weights {4, 8} and {2, 6}. The test sets the filter weight of the erased string 11 to zero but keeps its columns in every tested row block. It omits only the weight-zero row from the lower estimate, since that row contributes solely to rejected columns.

For all 55 cuts the script checks the pulse, sector normalization, two occurrences of each retained column, the summed operator bound and the accepted map to tolerance 10⁻¹⁰. It measures each block's relative least eigenvalue directly. The resulting minimum certified probability is about 0.24753 for this draw. This small code tests the filter, with no estimate of the limiting optimum.

[Source](check.py) · [Scientific overview](../science/README.md) · [Main page](../README.md)
