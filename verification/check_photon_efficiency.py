"""Finite checks of photon efficiency and reference-preserving delivery."""
from decimal import Decimal, localcontext
from math import comb, exp, log2, sqrt

import numpy as np
from scipy.special import gammaln, logsumexp, xlogy
from scipy.stats import binom

from check_quantum_capacity import difference


def check_vacuum():
    """Direct loss/receiver posteriors for a binary input with tiny pulse mass."""
    def ambiguity(p, zero):
        # Stable entropy of (1-p, p*zero) with its total mass left in.
        v = p*zero
        return (1-p)*np.log1p(v/(1-p))/np.log(2) + v*log2((1-p+v)/v)

    eta = .75
    q = 1-eta
    j = 2
    # At fixed J the two zero-count posteriors both contribute to the slope.
    p = 2.**(-800)
    cost = p*j
    coefficient = (ambiguity(p, eta**j) - ambiguity(p, q**j))/(cost*log2(1/cost))
    assert abs(coefficient - (eta**j - q**j)/j) < .002
    assert abs(coefficient - eta**j/j) > .02  # Fault: drop receiver ambiguity.

    # E/J is small, and t = 12 beats a packet slope near 3.41.
    x = .2042
    slope = difference(x, q)/x
    assert abs(slope - 3.41080346) < 1e-7
    previous = float("inf")
    for j in (8, 12, 16, 20, 24):
        s = q*j*eta**j
        # Decimal avoids binary64 underflow past J=19. Use a series for
        # (1+x) ln(1+x), whose first omitted term has size x**5/20.
        with localcontext() as ctx:
            ctx.prec = 60
            D = Decimal
            e = D(2)**(-D(12)/D(s))
            p = e*D(q)*j
            def scaled(prob):
                v = p*D(prob)**j
                x = v/(1-p)
                assert x < D(".00001")
                # (1+x) ln(1+x) = x+x²/2-x³/6+x⁴/12+...
                small = x*(1+x*(D(1)/2+x*(-D(1)/6+x/12)))
                return ((1-p)*small-v*x.ln())/D(2).ln()/e
            value = float(scaled(eta)-scaled(q))
        assert 12 < value < previous
        previous = value
    assert previous < 12.06
    print(f"Packet D(x)/x at {x}: {slope:.8f}. Binary rate/e at J=24: {previous:.8f}")


def check_packets():
    """Marginalize all loss counts and packet offsets, including negative estimates."""
    rng = np.random.default_rng(2026)
    q = .25
    count = 0
    for j in (3, 9, 24):
        for m in (2, 10):
            for r in (0, 1, j-1):
                u = np.arange(int(r == 0), 35)  # Condition on N>0 before splitting.
                n = j*u+r
                lost = np.arange(n[-1]+1)
                law = binom.pmf(lost[None, :], n[:, None], q)
                np.testing.assert_allclose(law.sum(axis=1), 1, atol=1e-12, rtol=0)
                uhat = np.floor((lost/q-r)/j + .5).astype(int)
                alpha = np.log2(m*(1+j*j/(lost+1)))
                z = np.exp2(-alpha)
                length = np.log2((1+z)/(1-z)) + alpha*abs(u[:, None]-uhat)/m
                for weights in (rng.dirichlet(.1*np.ones(len(n))),
                                np.exp(-.3*n/j), np.r_[1., np.full(len(n)-1, 1e-12)]):
                    joint = law * (weights/weights.sum())[:, None]
                    marginal = joint.sum(axis=0)
                    cost = np.sum(joint*length)
                    entropy = 0.
                    for offset in range(m):
                        labels = (u+offset)//m
                        table = np.array([joint[labels == i].sum(axis=0)
                                          for i in np.unique(labels)])
                        entropy += (xlogy(marginal, marginal).sum()
                                    - xlogy(table, table).sum()) / (m*np.log(2))
                    assert -1e-12 < entropy <= cost + 1e-12
                    count += 1
    print(f"Packet-label cross entropy dominates direct entropy in {count} cases.")


def count_tail(n, weights, theta, slack):
    """Bound the tail by the log moment generating function and sum it separately."""
    D = Decimal
    y = [-(D(i)/32).ln()/D(2).ln() for i in weights]
    h = sum(D(i)*value/32 for i, value in zip(weights, y))
    active = [D(i)/16 - int(k == 0) for k, i in enumerate(weights)]
    mgf = sum(a*(theta*(v-y[0])).exp() for a, v in zip(active, y))
    g = mgf.ln()/2 - abs(theta)*slack - theta*(h-y[0])
    assert g < D("-.0111")

    # Independent probability sum over the three active-slot counts.
    m = n//2
    ll = np.log(np.asarray(active, dtype=float))
    logfact = gammaln(np.arange(m+1)+1)
    s = -np.log2(np.array(weights)/32)
    sign = 1 if theta > 0 else -1
    logs = []
    for i in range(m+1):
        j = np.arange(m-i+1)
        k = m-i-j
        info = (m+i)*s[0] + j*s[1] + k*s[2]
        bad = sign*(info-n*float(h)) > n*float(slack)
        if np.any(bad):
            prob = (logfact[m]-logfact[i]-logfact[j]-logfact[k]
                    + i*ll[0]+j*ll[1]+k*ll[2])
            logs.append(logsumexp(prob[bad]))
    direct = exp(logsumexp(logs))
    assert 0 < direct < float((n*g).exp())
    print(f"Exponent {g:.10f}, direct trinomial tail {direct:.6g}.")
    return h


def check_delivery():
    n = 4000
    with localcontext() as ctx:
        ctx.prec = 60
        D = Decimal
        b = count_tail(n, (17, 6, 9), D("-.5"), D(".043"))
        f = count_tail(n, (25, 6, 1), D(".15"), D(".147"))
        assert b-f > D(".565")
        assert 2**1401 < comb(n, n//2) and 2**n < 80*comb(n, n//2)
        # Round toward weaker bounds as in the analytical proof.
        delta = D("1.05e-19")
        assert 2*D("-44.4").exp() < delta
        decoupling = (80*D(2)**(1401-n*D(".375"))).sqrt()
        assert decoupling < D("1.13e-14")
        eps = D("6.5e-10")
        assert 2*delta.sqrt() + delta + decoupling < eps
        assert (2*eps).sqrt() < D("4e-5")
        print(f"Uniform reference half-trace bound after expurgation: {(2*eps).sqrt():.7g}.")


def check_haar_variance():
    """Contract the input moments directly on a projected three-slot channel."""
    d = 3
    v = np.zeros((3**d, 3**d, d))
    for i in range(d):
        for count in range(3):
            # Project out two distinguishable output strings on Bob's side.
            if (i, count) in ((0, 1), (2, 2)):
                continue
            b = count*3**i
            f = (2-count)*3**i
            v[b, f, i] = sqrt(comb(2, count)*.75**count*.25**(2-count))
    channel = np.einsum("bfi,bgj->fgij", v, v).reshape((27*27, d*d))
    bob = np.einsum("bfi,cfi->bc", v, v)/d
    env = np.einsum("bfi,bgi->fg", v, v)/d
    b2, f2 = np.trace(bob@bob), np.trace(env@env)
    identity = np.eye(d).ravel()
    omega = np.outer(identity, identity)
    diag = (np.eye(d*d)+omega)/(d*(d+1))
    off = (np.eye(d*d)-omega/d)/(d*d-1)
    for k in (1, 2, 3):
        direct = (np.trace((channel.T@channel)@(diag+(k-1)*off))-f2)/k
        moment = (d*b2-f2)*(k*d-1)/(k*(d*d-1))
        assert abs(direct-moment) < 1e-12 and direct <= b2+1e-12
        assert abs(direct - (moment+f2/k)) > 1e-3  # Fault: omit centering.
    print("Haar variance matches the projected channel contraction for k=1,2,3.")


if __name__ == "__main__":
    check_vacuum()
    check_packets()
    check_haar_variance()
    check_delivery()
