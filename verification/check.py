"""Finite checks for the rotation bound and exact accepted map. Python 3.10+, NumPy."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod
import numpy as np


def require(test, message):
    if not test:
        raise AssertionError(message)


def multiplicity_ratio(shape):
    d = len(shape)
    a = prod(factorial(i) for i in range(d))
    b = prod(factorial(x + d - 1 - i) for i, x in enumerate(shape))
    return Fraction(factorial(sum(shape)) * a, b)


def rotation_dimension(shape):
    return prod(Fraction(shape[i] - shape[j] + j - i, j - i)
                for i, j in combinations(range(len(shape)), 2))


def partitions(size, rows, cap):
    if rows == 1:
        if size <= cap:
            yield [size]
        return
    for x in range((size + rows - 1) // rows, min(size, cap) + 1):
        for rest in partitions(size - x, rows - 1, x):
            yield [x] + rest


def check_finite_sum(d, k, q, t):
    n0 = d * q
    lam = [q + k] + [q] * (d - 1)
    rect = [q] * d
    mass = direct = tilted = Fraction(0)
    for mu in partitions(t, d, q):
        beta = [a - b for a, b in zip(lam, mu[::-1])]
        gamma = [a - b for a, b in zip(rect, mu[::-1])]
        size = rotation_dimension(mu) ** 2 * multiplicity_ratio(mu)
        weight = size * multiplicity_ratio(gamma) / multiplicity_ratio(rect)
        mass += weight
        direct += size * multiplicity_ratio(beta) / multiplicity_ratio(lam)
        tilted += weight * prod(
            Fraction((n0-t+i)*(q+d-1+i), (n0+i)*(q+d-1+i-mu[-1]))
            for i in range(1, k + 1))
    cap = prod(Fraction((n0-t+i)*(q+d-1+i)*d, (n0+i)*(d*(q+d-1+i)-t))
               for i in range(1, k+1))
    require(mass == 1 and direct == tilted and direct <= cap, "singlet sum")
    return direct


def check_averaged_cut(d, k, q):
    """Build the untwirled input as k wires and q antisymmetric blocks."""
    n = k + d * q
    eps = np.zeros([d] * d)
    for p in permutations(range(d)):
        inversions = sum(p[i] > p[j] for i, j in combinations(range(d), 2))
        eps[p] = (-1)**inversions / np.sqrt(factorial(d))
    vec = np.eye(d**k).ravel()
    for _ in range(q):
        vec = np.kron(vec, eps.ravel())
    code = vec.reshape([d**k] + [d]*n)
    dim = d**(k+2)
    gram = np.zeros((dim, dim))
    for i, j in permutations(range(1, n+1), 2):
        # Survivor permutations disappear upon forming the Gram matrix.
        amps = np.moveaxis(code, (i, j), (1, 2)).reshape(dim, -1)
        gram += amps @ amps.T / (n*(n-1))
    require(abs(np.trace(gram) - d**k) < 1e-10, "normalization")
    lam = [q + k] + [q] * (d - 1)
    eye = np.eye(d*d)
    for z in [1, -1]:
        mu = ([2, 0] if z == 1 else [1, 1]) + [0] * (d-2)
        basis = np.column_stack([
            (eye[:, d*i+j] + z*eye[:, d*j+i]) / np.sqrt(2 + 2*(i == j))
            for i in range(d) for j in range(i + int(z == -1), d)])
        block = np.kron(np.eye(d**k), basis)
        smallest = np.linalg.eigvalsh(block.T @ gram @ block)[0]
        beta = [x - y for x, y in zip(lam, mu[::-1])]
        expected = (multiplicity_ratio(beta) / multiplicity_ratio(lam)
                    if min(beta) >= 0 else Fraction(0))
        require(abs(smallest - float(expected)) < 1e-10, "rotation normalization")
        if (d, k, q, z) == (3, 2, 2, 1):
            wrong = expected * rotation_dimension(beta) / rotation_dimension(lam)
            require(expected == Fraction(1, 28) and wrong == Fraction(9, 56)
                    and abs(smallest - float(wrong)) > 0.1, "missing dimension")


def types(m, d):
    if d == 1:
        yield (m,)
    else:
        for a in range(m+1):
            for rest in types(m-a, d-1):
                yield (a,) + rest


def strings(counts):
    return factorial(sum(counts)) // prod(factorial(i) for i in counts)


def check_phase_minimum(d, k, q, t):
    answer = Fraction(0)
    n0 = d*q
    for w in types(t, d):
        if max(w) > q:
            continue
        def ratio(ell):
            a = [q+x for x in ell]
            return Fraction(strings([x-y for x, y in zip(a, w)]), strings(a))
        exact = min(ratio(ell) for ell in types(k, d))
        pred = Fraction(strings([q-x for x in w]), strings([q]*d))
        pred *= prod(Fraction((n0-t+i)*(q+i), (n0+i)*(q+i-min(w)))
                     for i in range(1, k+1))
        require(pred == exact, "phase minimum")
        answer += strings(w) * exact
    return answer


def check_decoder():
    # The logical label is two active bits followed by one passive bit.
    rng = np.random.default_rng(55031)
    n, k, r, t = 8, 2, 1, 2
    size = 2**(k+r)
    v = np.zeros((2**n, size), complex)
    for count in range(k+1):
        cols = [i for i in range(size) if (i >> r).bit_count() == count]
        rows = [i for i in range(2**n) if i.bit_count() == 3 + count]
        shape = (len(rows), len(cols))
        z = rng.normal(size=shape) + 1j*rng.normal(size=shape)
        v[np.ix_(rows, cols)] = np.linalg.qr(z, mode="reduced")[0]
    require(np.linalg.norm(v.conj().T @ v - np.eye(size)) < 1e-12, "encoder")
    phase = 0.381
    phys = np.array([np.exp(1j*phase*(n-2*i.bit_count())) for i in range(2**n)])
    logical = np.array([np.exp(1j*phase*(k-2*(i >> r).bit_count())) for i in range(size)])
    require(np.linalg.norm(phys[:, None]*v-v*logical) < 1e-12, "covariance")
    means = [min(Fraction(comb(n-t, a-e.bit_count()), comb(n, a))
                 for a in range(3, 6)) for e in range(2**t)]
    weights = np.array(means, float)
    target = np.kron(np.eye(size), np.diag(np.sqrt(weights)))
    cuts = 0
    for erased in combinations(range(n), t):
        kept = tuple(i for i in range(n) if i not in erased)
        matrix = v.reshape([2]*n+[size]).transpose(kept+(n,)+erased)
        matrix = matrix.reshape(2**(n-t), -1)
        raw = target @ np.linalg.pinv(matrix)
        scale = 0.95 / max(1, np.linalg.norm(raw, 2))
        decoder = scale * raw
        require(np.linalg.norm(decoder, 2) <= 1, "contraction")
        require(np.linalg.norm(decoder @ matrix - scale*target) < 1e-10,
                "all composite Kraus operators")
        require(0 < scale**2 * weights.sum() <= 1, "acceptance")
        cuts += 1
    require(cuts == 28, "cuts")


if __name__ == "__main__":
    require(check_finite_sum(2, 2, 2, 2) == Fraction(8, 15), "six qubits")
    require(check_phase_minimum(2, 2, 2, 2) == Fraction(10, 15), "six phases")
    for d in range(2, 11):
        k = 1 if d < 8 else 2
        check_finite_sum(d, k, d, (d*d+k)//4)
    for d, k, q in [(2, 2, 2), (2, 2, 1), (3, 2, 1), (3, 2, 2), (3, 3, 1), (4, 2, 1)]:
        check_averaged_cut(d, k, q)
    for d, k, q in product(range(2, 5), range(1, 5), range(1, 4)):
        check_phase_minimum(d, k, q, (d*q+k)//4)
    check_decoder()
    print("PASS: rotation sum, raw Gram spectra, phase minima and 28 physical cuts")
