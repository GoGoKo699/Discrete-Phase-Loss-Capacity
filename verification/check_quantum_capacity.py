"""Finite input, flag and Gaussian packet checks. All rates use bits."""
from math import comb, exp, floor, log2, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import entr
from scipy.stats import binom


def entropy(p):
    return float(entr(np.asarray(p)).sum() / np.log(2))


def spectrum(rho):
    eig = np.linalg.eigvalsh(rho)
    assert eig.min() >= -1e-13
    np.testing.assert_allclose(eig.sum(), 1.0, atol=1e-13, rtol=0)
    return eig.clip(min=0)


def beam_splitter(d, eta):
    """Return V[b,l,n] on the full space reachable from n < d."""
    v = np.zeros((d, d, d))
    for n in range(d):
        for b in range(n + 1):
            v[b, n - b, n] = sqrt(comb(n, b) * eta**b * (1 - eta)**(n - b))
    return v


def transmitted(v, rho):
    return np.einsum("bln,nm,clm->bc", v, rho, v.conj())


def check_binary():
    # No residue flag. Keep the digital twirl environment and reference.
    v = beam_splitter(3, 0.75)
    psi = np.zeros((2, 3, 3, 2), complex)
    for i, n in enumerate([0, 2]):
        for j in range(2):
            psi[i, :, :, j] = (-1)**(j * n) * v[:, :, n] / 2
    out = psi.transpose(1, 0, 2, 3).reshape(3, -1)
    env = psi.transpose(2, 3, 0, 1).reshape(6, -1)
    b = spectrum(out @ out.conj().T)
    l = spectrum(env @ env.conj().T)
    np.testing.assert_allclose(32*b, [6, 9, 17], atol=1e-12, rtol=0)
    np.testing.assert_allclose(32*l, [0, 0, 0, 1, 6, 25], atol=1e-12, rtol=0)

    # The only ambiguous outcome for either observer is zero.
    def ambiguous(z):
        return ((1 + z) * log2(1 + z) - z * log2(z)) / 2

    ic = entropy(b) - entropy(l)
    assert abs(ic - (ambiguous(9 / 16) - ambiguous(1 / 16))) < 1e-12
    print(f"Two levels: {ic:.12f} qubits/use")


def check_extension():
    # Compare V with digital twirl to a residue-copy dilation. Use a mixed
    # state with complex coherences both inside and across residue classes.
    d, j = 8, 3
    rng = np.random.default_rng(843)
    a = rng.normal(size=(d, 3)) + 1j * rng.normal(size=(d, 3))
    rho = a @ a.conj().T
    rho /= np.trace(rho)
    n = np.arange(d)
    phases = np.exp(2j * pi * np.outer(np.arange(j), n) / j)
    averaged = np.einsum("kn,nm,km->nm", phases, rho, phases.conj()) / j
    for eta in (0.25, 0.5, 0.75, 1.0):
        v = beam_splitter(d, eta)
        w = np.zeros((d, j, d, j, d))
        for k in n:
            r = k % j
            w[:, r, :, r, k] = v[:, :, k]
        w = w.reshape(d*j, d*j, d)
        b = transmitted(w, rho)
        l = transmitted(w.transpose(1, 0, 2), rho)
        b_blocks = np.einsum("brcr->rbc", b.reshape(d, j, d, j))
        l_blocks = np.einsum("brcr->rbc", l.reshape(d, j, d, j))
        np.testing.assert_allclose(
            b_blocks.sum(axis=0), transmitted(v, averaged), atol=1e-13, rtol=0
        )
        large, small = (b_blocks, l) if eta >= 0.5 else (l_blocks, b)
        deg = beam_splitter(d, min(eta, 1 - eta) / max(eta, 1 - eta))
        mapped = np.zeros_like(small)
        for r in range(j):
            mapped[r::j, r::j] = transmitted(deg, large[r])
        np.testing.assert_allclose(mapped, small, atol=1e-13, rtol=0)
        if eta >= 0.5:
            before = entropy(spectrum(b)) - entropy(spectrum(l))
            after = entropy(b.diagonal().real) - entropy(l.diagonal().real)
            assert after >= before - 1e-12
    print("Residue flags, degradation and phase averaging passed")


def gaussian_ambiguity(v):
    if v == 0:
        return 0.0
    # Sum discrete posterior entropies and compare with differential entropy.
    k = np.arange(-12, 13)

    def masses(r):
        return np.exp(-(r + k)**2 / (2*v)) / sqrt(2*pi*v)

    def integrand(r):
        p = masses(r)
        return p.sum() * entropy(p / p.sum())

    def wrapped(r):
        z = masses(r).sum()
        return -z * log2(z)

    f = quad(integrand, -0.5, 0.5, epsabs=1e-12)[0]
    h = quad(wrapped, -0.5, 0.5, epsabs=1e-12)[0]
    assert abs(f - (log2(2*pi*exp(1)*v)/2 - h)) < 1e-10
    return f


def difference(x, q):
    return gaussian_ambiguity((1-q)*x) - gaussian_ambiguity(q*q*x/(1-q))


def packet(j, width, q, x):
    origin = floor(x*q*j - (width - 1)/2)
    levels = j * (origin + np.arange(width))
    assert levels.min() >= 0 and levels.mean() <= x*q*j*j

    def count_entropy(p):
        radius = 11*np.sqrt(p*(1-p)*levels)
        lo = np.floor(p*levels - radius).astype(int)
        hi = np.ceil(p*levels + radius).astype(int)
        y = np.zeros(hi.max() - lo.min() + 1)
        for n, start, end in zip(levels, lo, hi):
            y[start-lo.min():end-lo.min()+1] += binom.pmf(np.arange(start, end+1), n, p)/width
        assert abs(y.sum()-1) < 1e-8
        return entropy(y)

    return count_entropy(1-q) - count_entropy(q)


def check_packets():
    for m in (1, 3, 16):
        offset = np.arange(m)
        for left in (-34, 0, 5, 89):
            for right in (-2, 0, 39):
                crossed = np.abs((left+offset)//m - (right+offset)//m).sum()
                assert crossed == abs(left-right)

    q = 0.25
    local = difference(0.5, q)
    dim = difference(0.05, q)
    assert abs(local-1.28259695865) < 1e-9 and abs(dim-0.03948064862) < 1e-9
    assert 0.1*local > dim
    print(f"Local rates: {dim:.9f}, {local:.9f}. Duty cycle: {0.1*local:.9f}")
    for j, width, expected in [(1024, 8, 1.111791), (2048, 32, 1.238769),
                               (4096, 64, 1.260353)]:
        rate = packet(j, width, q, 0.5)
        assert abs(rate-expected) < 2e-6
        print(f"J={j}, width={width}, input rate={rate:.9f}")


if __name__ == "__main__":
    check_binary()
    check_extension()
    check_packets()
