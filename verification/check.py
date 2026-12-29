"""Compare Gram spectra, random walks, two packing LPs and actual effects."""
from itertools import product
from math import comb

import numpy as np
from scipy.optimize import linprog


def check(n, photons):
    words = np.array(list(product(range(3), repeat=n)))
    gram = np.cos(2 * np.pi * (words[:, None] - words) / 3).mean(axis=2) ** photons
    weights = np.fft.fftn(gram[0].reshape((3,) * n)) / 3**n
    p = np.zeros_like(weights.real)
    p[(0,) * n] = 1
    for _ in range(photons):
        p = sum(np.roll(p, s, axis=i) for s in (-1, 1) for i in range(n)) / (2*n)
    assert np.max(abs(weights - p)) < 1e-11
    p = p.flatten()
    cubes, columns, costs = [], [], []
    for spec in product(range(-1, 3), repeat=n):
        k = spec.count(-1)
        if k:
            free = np.array(spec) == -1
            inside = np.all((words == spec) | free, axis=1)
            cubes.append((inside, free))
            columns.append(inside / 3**k)
            costs.append(-k)
    full = linprog(costs, A_ub=np.array(columns).T, b_ub=p, method="highs")
    assert full.success
    if n <= 3:
        states = np.sqrt(p)[:, None] * np.exp(2j*np.pi*(words @ words.T)/3)
        effect = np.zeros_like(states)
        for (inside, free), mass in zip(cubes, full.x):
            if mass <= 1e-12:
                continue
            k = sum(free)
            assert np.min(p[inside]) > 0
            for label in product(range(3), repeat=k):
                v = np.zeros(len(p), dtype=complex)
                phase = 2j*np.pi*(words[inside][:, free] @ label)/3
                v[inside] = np.sqrt(mass/p[inside]) * np.exp(phase) / 3**k
                target = mass * np.all(words[:, free] == label, axis=1)
                assert np.max(abs(abs(v.conj() @ states)**2 - target)) < 1e-10
                effect += np.outer(v, v.conj())
        assert np.linalg.eigvalsh(effect)[-1] <= 1 + 1e-10

    count = (words != 0).sum(axis=1)
    budget = np.bincount(count, weights=p, minlength=n+1)
    columns, costs = [], []
    for k in range(1, n+1):
        for offset in range(n-k+1):
            col = np.zeros(n+1)
            for j in range(k+1):
                col[offset+j] = comb(k, j)*2**j / 3**k
            columns.append(col)
            costs.append(-k)
    reduced = linprog(costs, A_ub=np.array(columns).T, b_ub=budget, method="highs")
    assert reduced.success and abs(reduced.fun - full.fun) < 1e-8
    assert -reduced.fun <= 3*(photons - p @ count) + 1e-8
    return -reduced.fun / n


if __name__ == "__main__":
    for length in range(1, 6):
        rates = [round(float(check(length, q)), 7) for q in range(6)]
        assert rates[:2] == [0, 0]
        if length == 2:
            assert rates[2] == 9/16 and rates[2] != 3/16
        print(length, rates)
