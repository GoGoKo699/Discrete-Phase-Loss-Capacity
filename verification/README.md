# Numerical verification

These checks exercise concrete implementation risks in the analytical theorem.
They are **finite numerical checks, not a proof, a capacity computation, or a
search over all inputs**. The scientific arguments establish the statements for
all alphabet sizes and all finite-mean states.

## Reproduce

The committed output was generated with Python **3.12.14**, NumPy **2.3.5**, and
SciPy **1.17.0**. The numerical packages are pinned in `requirements.txt`. From the
repository root, run:

```bash
python -m pip install -r verification/requirements.txt
python verification/check_theorem.py
python verification/check_critical_displacement.py
python verification/check_phase_jitter.py
python verification/check_quantum_capacity.py
python verification/check_photon_efficiency.py
```

The base theorem checker uses the fixed seed `20261105`, takes about one second
in the recorded environment, and writes `verification/results.json`. An
alternative output path can be supplied with `--output`. No network or
external data are needed after installing the dependencies. The base checker
stops at the first failed check and records **159 checks** on a successful run.

## Shrinking budgets and finite blocks

[check_photon_efficiency.py](check_photon_efficiency.py) tests the [rare-pulse transition](../science/photon-efficiency.md) and the [finite block](../science/finite-block.md). The two parts check different quantities.

- At 75% transmission, the fixed-alphabet check uses explicit vacuum posteriors. Omitting Bob's ambiguity changes the leading coefficient at two phases from 0.25 to 0.28125. Numerical quadrature gives a bright-packet slope of 3.41080346 at scaled intensity 0.2042. At the much smaller budget specified by $`t=12`$ and $`J=24`$, the binary rate divided by scaled energy is 12.05309123. The calculation uses decimal arithmetic and a short logarithm series to retain the tiny pulse weight. The chosen packet is illustrative.
- The packet-label check directly marginalizes all losses and packet offsets for 54 choices of alphabet, width, residue and prior. It compares the conditional entropy with the cost of the geometric error distribution in the proof.
- For the finite code, the script contracts the Haar moments through a projected three-slot isometry at three code dimensions. Omitting the squared mean fails this comparison. It also calculates the two 4,000-slot tail bounds with 60-digit decimal arithmetic and separately sums the active-slot trinomial probabilities in log space.

| Tail | Natural log bound per mode | Direct probability |
|---|---:|---:|
| Receiver lower tail | −0.01125027 | $`1.135\times10^{-21}`$ |
| Environment upper tail | −0.01113973 | $`1.770\times10^{-21}`$ |

Using the weaker exponent −0.0111 on each side gives a bound of 0.00003606 on worst-case trace distance after restricting the code. The proof uses the exponential bounds. The direct probability sums check the signs, multiplicities and information thresholds. No 4,000-mode encoder matrix is constructed.

## Quantum capacity and number packets

[check_quantum_capacity.py](check_quantum_capacity.py) tests the [unassisted formula and packet limit](../science/quantum-capacity.md) in four ways.

- It constructs the joint state of a reference, receiver, lost mode and random-phase label at two phases and 75% transmission. The reduced spectra agree with the exact count probabilities and give 0.565006607192 qubits per use for the chosen two-level input, within $`10^{-12}`$ of the posterior calculation.
- For a mixed eight-level state with complex coherences, it traces out a residue copy and compares the output with explicit phase averaging. At transmissions 0.25, 0.5, 0.75 and 1 it checks the appropriate degrading direction by a second beamsplitter, within $`10^{-13}`$ per matrix element. Where the receiver degrades to the environment, it checks that the phase average preserves or increases coherent information.
- It checks the integer boundary count for shifted packets, including negative estimates. For the variances in the example it integrates Gaussian posterior entropies and compares with the wrapped-density formula within $`10^{-10}`$ bits. The numerical integration sums integer shifts from −12 through 12.
- At loss probability 0.25 and scaled energy 0.5, it builds the two binomial count distributions for uniform packets of consecutive residue-zero levels. The numerical sums use windows extending 11 standard deviations on each side, checking total mass to $`10^{-8}`$. The rates below are regression targets within $`2\times10^{-6}`$ bits.

| Phase count | Packet width | Input rate in qubits per use |
|---:|---:|---:|
| 1024 | 8 | 1.111791 |
| 2048 | 32 | 1.238769 |
| 4096 | 64 | 1.260353 |

The local Gaussian packet limit is about 1.282597 qubits per use. The finite examples vary both parameters and illustrate the approach. The proof first takes the alphabet size to infinity at fixed packet width and then increases the width. None of these numerical rates optimizes over all photon distributions.

## Weak displacement check

The standard-library script [check_critical_displacement.py](check_critical_displacement.py) applies the attenuator–amplifier dilation to an equal mixture of vacuum and one lattice step. For each shift, it computes the two-state environment Gram spectrum. It computes coherent information both from the receiver and environment entropies and from the shift-conditioned rate less the alias penalty. The calculation uses a cutoff of 48 in both the loss and gain counts, and each row reports a bound on the omitted probability mass. The checks cover displacement alone, combined loss and displacement, and pure loss. The [binary example](../science/critical-displacement.md#binary-check) gives an independent closed form for the limiting values.

## Residual phase jitter checks

[check_phase_jitter.py](check_phase_jitter.py) exercises the receivers and tag
identities in the [residual phase analysis](../science/phase-jitter.md). It
prints its JSON results or saves them to the path supplied with `--output`.

- At fixed loss, the script builds the two-qubit state for each accepted Fock
  pair from the loss counts. It checks the per-outcome partial-transpose
  criterion and compares the total acceptance probability and phase-corrected
  Bell fidelity with independently integrated Gaussian densities. The cases
  use a folded Gaussian law and a cosine density whose first nonzero harmonic
  is the second, with a complex Fourier coefficient.
- With weak loss and displacement, the script diagonalizes the environment
  Gram matrices for the equal-weight vacuum and one-step input. It compares
  the physical coherent information with the flagged rate less the
  shift-alias cost and checks convergence to the binary Poisson formula. The
  cases include phase-tag orthogonality and phase alignment, pure loss,
  displacement alone, and loss with displacement. The script bounds the
  probability omitted by the count cutoff of 48.
- For a recentered window, a moving harmonic outside the window leaves the
  local phase-tag Gram matrix equal to the identity, even after translating
  the labels by a million. A phase-only binary prior whose separation follows
  that harmonic retains positive coherent information.

These calculations evaluate selected priors and alphabet sizes. The
first-moment tail bound, fixed-loss capacity threshold, and optimized
weak-channel limit follow from the analytical arguments.

## What is checked

| Part | Concrete checks |
|---|---|
| Classical converse | Construct the joint law of photon number, lost count, and residue directly for finite-support distributions. Check normalization, marginals, the centered-binomial second moment, the pointwise rounding inequality, the conditional integer-translation entropy identity, and the integer-error entropy bound. Cases include vacuum, a truncated geometric law, separated peaks, a rare bright tail, and one residue class. |
| Arbitrary references | Construct conditional pure reference–receiver states using orthogonal, identical, and deliberately nonorthogonal reference vectors. Check equality of the two marginal entropies and the reference entropy upper bound by the classical posterior entropy. Orthogonal vectors saturate the bound; identical vectors give zero entanglement; the nonorthogonal example has a strict gap. |
| Displacement matrix elements | Compare the finite normal-ordered sum against an independent associated-Laguerre evaluation for complex displacements. Check Gram Hermiticity and the coherent-state vacuum overlap, including its Weyl phase. |
| Exact recovery instrument | Check the left inverse and trace-nonincreasing success operator. Simulate the encoded mixed phase branches and recovery on random entangled and Bell-like reference–data states. Check the full successful output against the predicted scalar multiple of the pure-loss output, the success probability, and the reference marginal. |
| Energy and rate | Compute the finite-support input and lost-count entropies, reverse coherent information, charged carrier energy, and rate after heralding. Evaluate an explicit analytic uniform Gram bound and compare it with eigenvalues for seven alphabet sizes. Check finite-cutoff entropy convergence against an explicit geometric-tail bound. |
| Critical crossover | Build the reference–receiver density matrix and independently compute its forward coherent information. Check the loss-residue identity, the entropy penalty from unresolved loss, and the bound after predetermined time sharing. Compare a binary input against its closed form and Poisson limit. Check a rounded prior with two residue labels that merge, including its photon cost and conditional entropy. |

### Avoiding a misleading optical cutoff

The data cutoff $`M`$ is part of the proposed code. Displaced codewords themselves
have infinite Fock support. The script does **not** approximate their inner
products by projecting displaced states onto a second, artificial photon cutoff.
Instead it evaluates the exact entries

```math
\langle m|D(\delta)|n\rangle
=e^{-|\delta|^2/2}\sqrt{m!n!}
\sum_{k=0}^{\min(m,n)}
\frac{\delta^{m-k}(-\delta^*)^{n-k}}
     {(m-k)!(n-k)!k!}.
```

For recovery, it uses finite orthonormal coordinates on the exact span of the
codewords: the synthesis map is represented by $`G^{1/2}`$, and the stacked left
inverse by $`G^{-1/2}`$. This preserves the physical Gram matrix without
truncating displaced optical states. The operation can be extended by zero
outside this span and completed by a failure outcome.

The probability tolerance is $`4\times10^{-12}`$, with relative scaling for the
centered second moment. Entropy checks use $`5\times10^{-10}`$ bits, and matrix
identities use $`3\times10^{-10}`$ in the specified operator or Frobenius norm.
Each check and its actual value, bound, and tolerance are retained in the JSON.
Underflowed binomial tails are omitted only below floating-point resolution;
normalization and input marginals are checked afterward.

## Fixed-loss carrier example

Take

```math
\eta=0.7,\qquad M=2,\qquad
p=(4,2,1)/7,\qquad A=1.2J.
```

The input data mean is $`4/7`$, and its reverse coherent information is

```math
R_0=H(p)-H(L)\approx0.6835261561.
```

The **charged physical input energy** per attempted channel use is

```math
E=\frac47+\frac{72}{35}J^2
  \approx\frac47+2.0571428571J^2.
```

The first field moment of the Fock-diagonal data marginal is zero, so there is no
displacement cross term. Both failed and successful attempts count.

For this example, the positive polynomial in the analytic envelope is

```math
B_2(d)=\tfrac12d^4+\sqrt2\,d^3+(3+\sqrt2)d^2+(2+2\sqrt2)d+3.
```

Define the exact analytic lower bound

```math
b_*=1-\frac{2B_2(24/5)e^{-288/25}}{1-16e^{-864/25}}.
```

The bound gives $`s\ge b_*`$ and $`sR_0\ge b_*R_0`$ for every $`J\ge2`$.
Floating-point evaluation gives $`b_*\approx0.9890834744`$ and
$`b_*R_0\approx0.6760644254`$. These decimals are approximate evaluations of
the exact expression, not interval-certified numerical bounds. The construction
has a substantial margin above the illustrative target of $`0.5`$ ebits per
attempted use.

| $`J`$ | Numerically evaluated $`\lambda_{\min}(G)`$ | Charged photons per attempt |
|---:|---:|---:|
| 2 | 0.9975715971 | 8.8000 |
| 3 | 0.9999950332 | 19.0857 |
| 4 | 0.9999998246 | 33.4857 |
| 8 | 0.9999999949 | 132.2286 |
| 16 | 0.9999999981 | 527.2000 |
| 32 | 0.9999999985 | 2107.0857 |
| 64 | 0.9999999986 | 8426.6286 |

The smallest evaluated eigenvalue is $`0.9975715971`$, at $`J=2`$. The finite table
does not establish a bound for untested alphabet sizes. Uniformity comes from the
analytic estimate: if $`B_M(d)`$ is the sum of absolute monomials in the cutoff
displacement matrix and $`4a\ge\sqrt{2M}`$, then, with
$`r=2^{2M}e^{-24a^2}\lt 1`$,

```math
\lVert G-I\rVert
\le 2\sum_{h\ge1}B_M(4ah)e^{-8a^2h^2}
\le \frac{2B_M(4a)e^{-8a^2}}{1-r}.
```

The second inequality follows by bounding the ratio of successive positive
terms by $`r`$. The polynomial is defined explicitly in the script.

## Binary input at the critical loss scale

Use $`0`$ and $`J`$ photons with equal probability, set the loss probability to
$`q=1/J`$, and charge $`J/2`$ input photons per use. If $`L`$ is the lost count
and $`B`$ is the receiver photon number, the only ambiguity in $`H(N\mid L)`$
occurs at $`L=0`$. The only ambiguity in $`H(L\mid B)`$ occurs at $`B=0`$.
Define the entropy contribution of each ambiguous outcome by

```math
b(z)=\frac{(1+z)\log_2(1+z)-z\log_2 z}{2},\qquad b(0)=0.
```

The finite calculation of forward coherent information is

```math
I_c=b((1-1/J)^J)-b(J^{-J})\longrightarrow b(\exp(-1)).
```

| $`J`$ | Charged photons per use | Forward coherent information per use |
|---:|---:|---:|
| 8 | 4 | 0.551042304282 |
| 32 | 16 | 0.568927579978 |
| 128 | 64 | 0.573102116159 |
| 512 | 256 | 0.574128679970 |
| 2048 | 1024 | 0.574384274973 |

The Poisson limit of this input is approximately **0.574469380797**. It is an
achievable rate for one prior. The [critical-crossover theorem](../science/critical-crossover.md)
optimizes over all admissible priors.

The separate rounded-prior check collects counts at or above 64 in one
overflow outcome. It retains their total probability. Coarsening the counts
changes the conditional entropy by at most the overflow probability times the
logarithm of the index alphabet size. The checked overflow probability stays
below $`10^{-40}`$. The theorem treats the full count law and all priors under
the mean-energy bound.

## Limits of this verification

The finite-support checks cannot establish the converse for states with infinite
photon-number variance. That conclusion follows from the analytic conditional
second-moment identity, which requires only finite mean. The adaptive capacity
bound and reverse hashing likewise rely on their stated information-theoretic
theorems, not on these simulations.

The capacity checks use selected finite priors. The delivery checks use a small projected isometry and the count statistics of a fixed block. The limits of
capacity as loss and alphabet size vary follow from the exact theorem. Efficient
recovery hardware and correlated phases lie outside the tested models. The
leading unassisted energy constant follows by inverting the analytically
optimized limiting curve.

## Hosted mathematical display

The [browser collector](hosted/capture_hosted_math.cjs) compares the mathematical expressions in a pinned Git revision with their actual rendering on GitHub. It inspects every tracked Markdown page at widths of 1440 and 760 pixels, including formulas in tables. The [text contract](hosted/math-contract.json) adds explicit expected text for the overview, the photon-efficiency and delivery bounds, and repaired model displays.

The source and hosted sides have different roles. MathJax compiles the source into an expected MathML structure; Chromium reads the MathML actually supplied by GitHub. The collector compares symbols, scripts, fractions, labels, expression counts and bounded display geometry, then saves the HTML, screenshots, inventories and report. Inspect the screenshots as well: a structural pass does not establish visual legibility or scientific correctness.

To reproduce from an exact checked-out commit, install the browser dependencies outside the repository and use a new evidence directory:

```bash
npm install --prefix /tmp/phase-loss-hosted-deps playwright@1.56.1 mathjax-full@3.2.1
/tmp/phase-loss-hosted-deps/node_modules/.bin/playwright install chromium
checked_revision="$(git rev-parse HEAD)"
NODE_PATH=/tmp/phase-loss-hosted-deps/node_modules node --require ./verification/hosted/retry_529.cjs verification/hosted/capture_hosted_math.cjs \
  --root "$PWD" \
  --repository GoGoKo699/Discrete-Phase-Loss-Capacity \
  --revision "$checked_revision" \
  --contract verification/hosted/math-contract.json \
  --output /tmp/phase-loss-hosted-evidence
```

This requires Node.js 18 or later, Python 3.10 or later, Git and a compatible Chromium environment. The pinned commit must already exist on the public repository: local working changes are not the hosted source. A report passes only for its recorded revision and page scope. The read-only pull-request workflow runs the same full-page comparison and retains its diagnostic captures for seven days. A failed request or rendering check remains failed until a fresh, successful capture is inspected.

The [transport adapter](hosted/retry_529.cjs) retries an HTTP 529 response at most three times, after 3, 7 and 15 seconds, using the same page, URL and browser context. It stops retrying if the response indicates an access or policy denial. Other status codes and browser errors propagate immediately. Each observed 529 response is logged; the collector still requires an actual successful page response and the complete mathematical comparison.
