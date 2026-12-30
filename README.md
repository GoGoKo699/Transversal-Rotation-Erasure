# What does a change of rotation axis cost after erasure?

**A memory can recover perfectly on almost every attempt if it must support a common set of diagonal phase shifts. Require all rotations instead, and even its best guaranteed chance of perfect recovery goes to zero.** The two memories store the same amount of quantum data, use the same carriers and learn exactly which quarter was lost.

Each carrier has $`d`$ levels. Let $`k=\lfloor d^{1/3}\rfloor`$ and use $`n=d^2+k`$ carriers. Applying the same transformation to every carrier must implement that transformation on the first $`k`$ logical qudits while leaving the remaining logical data alone. We encode isometrically at a rate approaching one half. The decoder may announce failure. On success it must return the entire input exactly, even when entangled with another system.

| Required transversal action | Optimal worst-case success as the level count grows | Reason |
| --- | --- | --- |
| All diagonal phases of determinant one in a fixed basis | Tends to one | Every level is occupied often enough to hide the small logical changes in its count |
| All rotations in $`SU(d)`$ | Tends to zero | A single component of the joint rotation forces a loss factor of at most $`6/7+o(1)`$ per active qudit |

## How to protect the data under diagonal phases

1. Count occurrences of each level in a logical basis string on the active qudits. Encode the whole subspace with those counts, including the passive register, into physical strings with $`d`$ extra copies of each level. Use independent random isometries in these spaces, chosen once.
2. Given the erased locations, group the surviving basis by counts. Build a contraction from the known code amplitudes that reverses the encoding with a common success branch for all logical inputs.
3. Measure the success flag. The accepted operation preserves superpositions between different counts. The decoder never reads the lost systems.

The [construction](science/phase-code.md) proves existence of one code for **all** erasure patterns of the prescribed size. It permits dense joint operations. The group separation uses growing local dimension. No efficient implementation is claimed.

## What can one pulse do on qubits?

Suppose a common pulse of angle 2π/m must give Z on one active qubit and leave ⌊n/4⌋ passive qubits unchanged. For even m with m/√n → 3, the best guaranteed probability of exact recovery after any flagged quarter loss tends to **75.4233%**.

[Transversal Phase Resolution](https://github.com/GoGoKo699/Transversal-Phase-Resolution) calculates the common probability mass of two wrapped charge distributions. Our [survivor filter](science/pulse.md) attains that mass. Each erased string now contributes to several row blocks. Summing their full matrix bounds protects every passive input, even when some strings are rejected.

## Read and check

- [Scientific overview](science/README.md) · [Model and theorem](science/model.md) · [Exact recovery condition](science/filter.md)
- [Full-rotation bound](science/rotation-bound.md) · [Phase code](science/phase-code.md) · [What changes physically](science/meaning.md)
- [Six-qubit example](learning/README.md) · [30 milestones](learning/milestones.md) · [Textbook bridge](learning/bridge.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reading guide](llms.txt)

With Python 3.10 or newer and NumPy, run

```bash
python3 -B verification/check.py
python3 -B verification/pulse.py
```

The [verification guide](verification/README.md) explains the direct matrix tests, exact finite sums and the checks on the physical decoder.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
