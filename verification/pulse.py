"""Finite check of exact pulse recovery with two weights per active label.

Python 3.10+, NumPy. Tests the decoder algebra, not finite optimality or the limit.
"""
from itertools import combinations
from math import comb

import numpy as np


N, M = 11, 4
K = N // 4
S = N - K
P = 2**K  # passive dimension, also the number of erased strings here
L = 2*P
SECTORS = ((4, 8), (2, 6))
TOL = 1e-10


def require(test, message):
    if not test:
        raise AssertionError(message)


def weights(n):
    return np.array([x.bit_count() for x in range(2**n)])


def encoder():
    rng = np.random.default_rng(73291)
    full = weights(N)
    code = np.zeros((2**N, L), complex)
    raw = np.zeros_like(code)
    polar = {}
    for i, sectors in enumerate(SECTORS):
        for w in sectors:
            rows = np.flatnonzero(full == w)
            shape = (len(rows), P)
            z = (rng.normal(size=shape) + 1j*rng.normal(size=shape)) / np.sqrt(2*len(rows))
            eig, u = np.linalg.eigh(z.conj().T @ z)
            polar[i, w] = (u / np.sqrt(eig)) @ u.conj().T
            loc = np.ix_(rows, np.arange(i*P, (i+1)*P))
            raw[loc] = z / np.sqrt(len(sectors))
            code[loc] = raw[loc] @ polar[i, w]
            mass = code[loc].conj().T @ code[loc]
            require(np.linalg.norm(mass - np.eye(P)/len(sectors)) < TOL, "sector mass")
    require(np.linalg.norm(code.conj().T @ code - np.eye(L)) < TOL, "isometry")
    pulse = np.exp(2j*np.pi*full/M)
    target = np.repeat([1, -1], P)
    require(np.linalg.norm(pulse[:, None]*code - code*target) < TOL, "active Z")
    return raw, code, polar


def common_weights():
    # Probability per specific erased string, summed over all weight sectors.
    prob = np.zeros((2, P))
    for i, sectors in enumerate(SECTORS):
        for e in range(P):
            prob[i, e] = sum(comb(S, w-e.bit_count())/comb(N, w)
                             for w in sectors) / len(sectors)
    require(np.max(abs(prob.sum(axis=1)-1)) < TOL, "mixture mass")
    common = prob.min(axis=0)
    common[weights(K) == 2] = 0
    return common


def synthesis(code, erased):
    kept = tuple(j for j in range(N) if j not in erased)
    # Columns are indexed by (active qubit, passive basis index, erased string).
    arr = code.reshape([2]*N+[L]).transpose(kept+(N,)+erased)
    return arr.reshape(2**S, L*P)


def check_cut(raw, code, polar, erased, common):
    a, b = synthesis(raw, erased), synthesis(code, erased)
    gram = b.conj().T @ b
    summed = np.zeros_like(gram)
    lower = np.zeros(L*P)
    hits = np.zeros(L*P, int)
    for r in range(S+1):
        rows = weights(S) == r
        block = b[rows]
        summed += block.conj().T @ block
        # r=0 only contains rejected columns. In every other row block,
        # include *all* present columns, even those with erased weight two.
        if r == 0:
            require(np.linalg.norm(block[:, np.tile(common > 0, L)]) == 0, "omitted row")
            continue
        cols, means = [], []
        transformed = a[rows].copy()
        for i, sectors in enumerate(SECTORS):
            for e in range(P):
                w = r + e.bit_count()
                if w not in sectors:
                    continue
                group = (i*P + np.arange(P))*P + e
                transformed[:, group] = transformed[:, group] @ polar[i, w]
                cols.extend(group)
                means.extend([comb(S, r)/(len(sectors)*comb(N, w))]*P)
        require(np.linalg.norm(transformed - block) < TOL, "sector polar factors")
        if not cols:
            continue
        # Measure the relative eigenvalue in place of an asymptotic estimate.
        z = block[:, cols] / np.sqrt(means)
        ratio = np.linalg.eigvalsh(z.conj().T @ z)[0]
        require(ratio > 0, "block rank")
        lower[cols] += ratio*np.array(means)
        hits[cols] += 1
    require(np.linalg.norm(summed - gram) < TOL, "row sum")
    require(np.all(hits[np.tile(common > 0, L)] == 2), "repeated columns")
    require(np.linalg.eigvalsh(gram - np.diag(lower))[0] >= -TOL, "summed bound")
    allowed = common > 0
    cap = lower.reshape(L, P).min(axis=0)
    factor = min(1.0, np.min(cap[allowed]/common[allowed]))
    x = factor*common
    require(0 < x.sum() <= 1, "probability")
    target = np.diag(np.tile(np.sqrt(x), L))
    require(np.linalg.eigvalsh(gram - target @ target)[0] >= -TOL, "full Gram")
    decoder = target @ np.linalg.pinv(b)
    require(np.linalg.eigvalsh(decoder @ decoder.conj().T)[-1] <= 1+TOL, "contraction")
    require(np.linalg.norm(decoder @ b - target) < TOL, "all composite Kraus operators")
    return x.sum()


def rejected_column_trap():
    # Codewords |0>|+> and |1>|->. Keeping only e=0 falsely permits p=1/2.
    a0 = np.eye(2)/np.sqrt(2)
    a1 = a0 @ np.diag([1, -1])
    require(np.linalg.norm(a0.T @ a0 - np.eye(2)/2) < TOL, "restricted Gram")
    full = np.stack((a0, a1), axis=2).reshape(2, 4)
    bound = np.kron(np.eye(2), np.diag([0.5, 0.0]))
    require(np.linalg.eigvalsh(full.T @ full - bound)[0] < -0.1, "rejected column trap")


if __name__ == "__main__":
    rejected_column_trap()
    common = common_weights()
    arrays = encoder()
    scores = [check_cut(*arrays, cut, common) for cut in combinations(range(N), K)]
    require(len(scores) == 55, "cut count")
    print(f"PASS: pulse, full Gram and exact decoder on {len(scores)} cuts, "
          f"minimum certified success {min(scores):.8f}")
