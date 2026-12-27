# Quantum capacity without classical assistance

How much information can a receiver recover when no classical messages can pass between the laboratories? For an exact cyclic phase alphabet and pure loss, the answer compares two photon counts. The receiver benefits when even the environment cannot infer the input number. The receiver's own uncertainty about the transmitted number costs rate.

Use the [one-mode model](model.md) with a fresh uniform phase on each use, alphabet size $`J\ge2`$, transmissivity $`\eta`$ and loss probability $`q=1-\eta`$. Charge the unconditional mean number of input photons. There is no additional phase jitter or displacement noise. All entropies are in bits. Take the coding limit at each fixed channel and budget.

## Exact capacity at finite alphabet size

Let $`N=r+JU`$ denote a random input photon number, with $`r=N\bmod J`$. Write $`L\mid N\sim\mathrm{Bin}(N,q)`$ for the lost count and $`B=N-L`$ for the received count. For $`\eta\ge1/2`$, the unassisted quantum capacity in qubits per use is

```math
\begin{aligned}
Q(\eta,J,E)
  &=\sup_{\mathbb E N\le E}\Delta(N),\\
\Delta(N)
  &=H(N\mid L,r)-H(N\mid B,r).
\end{aligned}
```

The optimization ranges over all laws on nonnegative integers. For $`\eta\le1/2`$ the capacity is zero. At equality the two conditional entropies coincide. At zero loss the expression reduces to the [lossless value](rate_energy.md#theorem-4-exact-lossless-benchmark) $`g(E/J)`$.

For a concrete block length and worst-case error at the operating point below, see [finite-block delivery](finite-block.md).

**Example.** Let $`J=2`$, $`\eta=3/4`$ and take vacuum or two photons with equal probabilities. The receiver sees probabilities $`(17,6,9)/32`$ for counts zero through two. The lost counts have probabilities $`(25,6,1)/32`$. The coherent information is their entropy difference, about **0.56501 qubits per use**. The environment alone leaves 0.73647 bits of uncertainty about the input. The receiver's ambiguity costs the remaining 0.17146 bits. This example spends one mean photon and gives a feasible rate.

### A degradable extension for the upper bound

Let $`P_r`$ project onto residue $`r`$ and let $`V_\eta`$ be the pure-loss beamsplitter isometry into the receiver and environment modes. Following the [degradable extension strategy](../references/REFERENCES.md#ss2008), consider the isometry

```math
W=\sum_{r=0}^{J-1}
  (V_\eta P_r)\otimes |r\rangle_{B'}|r\rangle_{E'} .
```

The two copies of the residue make **both** reduced outputs block diagonal. In block $`r`$, each acts on the same subnormalized input $`P_r\rho P_r`$. The receiver sees pure loss with transmitted fraction $`\eta`$ and the environment sees fraction $`q`$, up to a known phase convention. Tracing out the receiver's flag gives the physical channel.

When $`\eta\ge1/2`$, further attenuation of the receiver mode with fraction $`q/\eta`$, keeping the flag and adjusting the phase, simulates the complementary output. Thus the extended channel is degradable. The number observable has a finite Gibbs partition function at positive inverse temperature. The extended output entropy is bounded by $`\log_2 J+g(\eta E)`$ at finite mean input $`E`$, and the analogous environment bound uses $`qE`$. [Wilde and Qi, Theorem 3](../references/REFERENCES.md#wildeqi2018) therefore give the extended channel's capacity as the supremum of its one-use coherent information. It upper-bounds the physical capacity. The proof requires degradability only for this extension.

Averaging the input over all phase rotations preserves energy and dephases each output in photon number by covariance. For either output $`\sigma`$ the entropy increase is the relative entropy $`D(\sigma\Vert\overline\sigma)`$ to its phase average. Indeed the two states have identical number and flag probabilities, and the entropies are finite. The degrading map sends the original and averaged receiver outputs to their respective environment outputs. Data processing makes the receiver entropy increase at least as large as the environment increase. A number-diagonal input therefore suffices for this optimization.

For such an input the flag entropies cancel. The bijections between $`(B,L)`$, $`(N,L)`$ and $`(N,B)`$ give

```math
\begin{aligned}
I_c&=H(B,r)-H(L,r)\\
      &=H(N\mid L,r)-H(N\mid B,r).
\end{aligned}
```

All these count entropies are finite by the [thermal entropy bound](model.md#entropy-notation). At $`\eta\le1/2`$ the environment instead simulates the receiver by attenuating its share with fraction $`\eta/q`$. The extended channel is then antidegradable and has zero quantum capacity by no-cloning, as does its receiver postprocessing.

### Reaching the bound without a flag

For each residue with positive weight, prepare a number-diagonal input with the conditional law of $`N`$ given that residue. Within a residue the cyclic rotation acts by a single phase. The [fixed-residue coherent information](critical-crossover.md#what-the-receiver-learns) is the difference between the receiver and lost-count entropies for that law. Use each residue in its prescribed fraction of a predetermined schedule. Coherent information adds on this product input, so its value per use is exactly the weighted difference in the formula.

For irrational frequencies, first reserve an arbitrarily small fraction of vacuum uses for slack, then approximate by rational frequencies. There are only finitely many residues and every used conditional mean and entropy is finite. The resulting finite periods respect the budget and approach the claimed rate by [energy-constrained coding](../references/REFERENCES.md#wildeqi2018). The vacuum-only case is immediate. The sender and receiver agree on the schedule before coding. No measurement of the full photon count is prescribed in the decoder.

## When the alphabet grows

Now suppose $`0\lt q_J\le1/2`$, $`Jq_J\to\infty`$ and $`q_J\to q_0`$. Put $`\eta_J=1-q_J`$ and $`\eta_0=1-q_0`$. Use the energy scale

```math
E_J=e q_J J^2,\qquad e\ge0.
```

This includes fixed positive loss up to one half and loss tending to zero more slowly than $`1/J`$. The [Poisson limit](critical-crossover.md#exact-capacity-in-the-critical-window) covers bounded, convergent $`Jq_J`$ at linear energy.

For a centered real Gaussian $`G_v`$ of variance $`v`$, let $`Z_v`$ be its nearest integer and $`R_v=G_v-Z_v`$ its fractional part in $`[-1/2,1/2)`$. Round ties upward. Define

```math
\begin{aligned}
F(v)&=H(Z_v\mid R_v),\qquad F(0)=0,\\
D(x)&=F(\eta_0 x)-F(q_0^2 x/\eta_0).
\end{aligned}
```

Here $`D(x)`$ measures the rate available from a packet of consecutive allowed Fock levels near $`xq_J J^2`$. The optimal limit permits different packets on different uses.

**Capacity theorem.** With a supremum over finite mixtures on $`x_i\ge0`$,

```math
\begin{aligned}
\lim_{J\to\infty}Q(\eta_J,J,E_J)&=A(e),\\
A(e)&=\sup\sum_i p_iD(x_i),\\
\sum_i p_i x_i&\le e,\quad
p_i\ge0,\quad \sum_i p_i=1.
\end{aligned}
```

When $`q_0=0`$, the two-way quantum and secret-key capacities have this same limit. At fixed nonzero loss the equality here concerns unassisted quantum communication only.

For example, at fixed $`q=1/4`$ numerical integration gives $`D(0.05)\approx0.03948`$ and $`D(0.5)\approx1.28260`$. Using the brighter packet on one tenth of the uses and vacuum otherwise gives about 0.12826 qubits per use at the first mean budget. Evaluating the local rate at the mean alone would miss this improvement. The [numerical check](../verification/README.md#quantum-capacity-and-number-packets) includes finite binomial packets.

## The ambiguity of an integer in Gaussian noise

For an integer $`Y`$ with $`\mathbb E|Y|\le a`$, the magnitude and the sign when nonzero give the [entropy estimate](converse.md#lemma-2-a-prior-uniform-integer-estimation-bound)

```math
H(Y)\le f(a)=g(a)+\min\{a,1\}.
```

Since rounding at most doubles the absolute value, $`F(v)\le f(2\sqrt v)`$. For $`v\gt0`$, partitioning the real line into unit cells gives

```math
F(v)=\tfrac12\log_2(2\pi\mathrm e v)-h(R_v),
```

where $`h`$ denotes differential entropy in bits and $`\mathrm e`$ is Euler's number. The density of $`R_v`$ is the sum of the unit translates of the Gaussian density. Its series converges uniformly on any compact positive variance interval by the Gaussian tail bound. This gives continuity of $`F`$ there, and the integer entropy estimate gives continuity at zero.

Take any finite-support integer $`T`$ independent of the noise. Observing $`T+G_v`$ is equivalent to observing its integer part $`T+Z_v`$ and remainder $`R_v`$. For given observations, $`T`$ and $`Z_v`$ determine one another. Hence

```math
\begin{aligned}
F(v)-H(T\mid T+G_v)
 &=I(Z_v;T+Z_v\mid R_v)\\
 &\le H(T+Z_v)-H(T).
\end{aligned}
```

The difference goes to zero for a uniform packet, even with an independent finite perturbation. To see this, write $`T=U_m+P`$ where $`U_m`$ is uniform on $`0,\ldots,m-1`$, $`P`$ is a fixed finite-support integer and the summands and noise are independent. Then $`H(T)\ge\log_2m`$. The entropy of the residue of $`T+Z_v`$ modulo $`m`$ is at most $`\log_2m`$. The remaining quotient satisfies

```math
\mathbb E\left|\left\lfloor
  \frac{U_m+P+Z_v}{m}\right\rfloor\right|
 =\frac{\mathbb E|P+Z_v|}{m}.
```

For each fixed integer shift, averaging over the offsets counts the number of boundaries crossed divided by the period. The quotient has one sign for that shift, so this works for negative shifts too. Its entropy tends to zero by the estimate above.

### Why uniform packets optimize the difference

Set $`v_E=\eta_0 x`$ and $`v_B=q_0^2 x/\eta_0`$. The first variance is at least the second. Couple the two Gaussian observations by adding independent Gaussian noise of variance $`v_E-v_B`$ to the receiver's observation. This coupling preserves each marginal. The difference

```math
H(T\mid T+G_{v_E})-H(T\mid T+G_{v_B})
```

is nonnegative and concave in the law of $`T`$. Indeed, for a mixture label $`C`$, its value on the mixture minus the average value is

```math
I(C;T+G_{v_B})-I(C;T+G_{v_E})\ge0
```

by data processing. The argument also works with zero variance. Every integer translate of a given input has the same difference. Averaging $`m`$ consecutive translates therefore cannot decrease it. The resulting input has precisely the form $`U_m+P`$ just analyzed. Letting $`m`$ grow bounds the original difference by $`D(x)`$. With $`P=0`$, uniform packets approach equality. This comparison controls the two uncertainties **together**, which is essential because the receiver term is subtracted.

## From binomial counts to a local packet

Write $`t=Jq_J`$. Hold the packet width $`M`$ fixed. For $`N=n_0+JT`$ with $`0\le T\lt M`$ integer and $`n_0/(q_J J^2)\to x`$, consider the observations

```math
Y_E=\frac{L-q_J n_0}{q_J J},
\qquad
Y_B=\frac{B-\eta_J n_0}{\eta_J J}.
```

Given the level index, each has conditional mean $`T`$. Writing $`x_N=N/(q_J J^2)`$, the conditional variances are $`\eta_J x_N`$ and $`q_J^2 x_N/\eta_J`$ respectively. Since $`x_N=n_0/(q_J J^2)+T/t`$, they tend to $`v_E`$ and $`v_B`$ uniformly over the packet. Each positive limiting variance yields the corresponding Gaussian observation for computing conditional entropy. Here are the details needed to justify using an entropy limit.

For a count with law $`\mathrm{Bin}(n,p)`$, add independent uniform noise in $`[-1/2,1/2)`$ **before** centering and scaling. Rounding in the original coordinates recovers the count, so the conditional entropy does not change. Put $`\sigma^2=np(1-p)`$. In either observation with positive limiting variance the denominator diverges and hence $`\sigma\to\infty`$. On $`|k-np|\le C\sigma`$, Stirling's formula gives, in natural logarithms,

```math
\begin{aligned}
\ln\Pr(\mathrm{Bin}(n,p)=k)
 &=-\ln(\sqrt{2\pi}\sigma)\\
 &\quad-\frac{(k-np)^2}{2\sigma^2}
       +O_C(\sigma^{-1}).
\end{aligned}
```

For uniformity as $`p`$ varies, both $`np`$ and $`n(1-p)`$ are at least $`\sigma^2`$. In the two factorial terms, Taylor expansion of $`z\ln z`$ about those means has summed cubic remainder bounded by a constant times $`C^3\sigma^3/\sigma^4`$. The logarithmic prefactor changes by $`O_C(1/\sigma)`$, and the Stirling errors are $`O_C(1/\sigma^2)`$.

Thus the count densities after adding the uniform variable after standardization converge in integrated absolute error on each bounded window, since the mesh goes to zero. Chebyshev's inequality and Gaussian tails control the mass outside as $`C`$ grows. Rescaling to the limiting positive variance preserves convergence in total variation. There are finitely many labels, so the comparison holds uniformly in their prior. At total variation distance $`\delta`$, the conditional entropy error for an alphabet of size $`M`$ is at most $`h_2(\delta)+\delta\log_2 M`$, by splitting the distributions into their common and residual masses as in the [Poisson proof](critical-crossover.md#proof-of-the-variational-limit).

For a zero limiting variance, round the corresponding observation to the nearest label. Chebyshev's inequality gives vanishing error and Fano's inequality gives vanishing conditional entropy. This includes both observations at $`x=0`$. A one-point packet is immediate.

Consequently the packet difference converges to the Gaussian difference for a fixed label prior. For arbitrary priors it is at most $`D(n_0/(q_J J^2))+o(1)`$, uniformly for scaled packet origins in any fixed compact interval. Otherwise a violating sequence has a subsequence whose origins converge, contradicting the uniform comparison just proved and continuity of $`D`$.

## Arbitrary photon distributions

The packet argument alone would leave open an advantage from input laws with long tails or separated peaks. To handle them, first choose $`M`$ and an independent offset $`S`$ uniform on $`0,\ldots,M-1`$. Split each residue into packets with label

```math
K=\left\lfloor\frac{U+S}{M}\right\rfloor .
```

Estimate $`U`$ from $`L,r`$ by rounding $`(L/q_J-r)/J`$ to the nearest integer $`\widehat U`$. Conditioning on $`N`$ before averaging gives

```math
\begin{aligned}
\mathbb E|U-\widehat U|
 &\le 2\sqrt{\frac{\eta_J\mathbb E N}{q_J J^2}}\\
 &\le 2\sqrt e.
\end{aligned}
```

This calculation uses the conditional binomial variance and only the **first** input moment. Let $`\widehat K`$ use the same offset and the estimated index. Averaging over the random packet boundaries gives

```math
\begin{aligned}
\mathbb E|K-\widehat K|
 &=\mathbb E|U-\widehat U|/M,\\
H(K\mid L,r,S)&\le f(2\sqrt e/M).
\end{aligned}
```

The second line follows by subtracting the estimate and dropping conditioning. The offset is an analysis device.

Condition the finite formula on the independent offset. Expanding each entropy first in the packet index and then within the packet gives the exact difference as the sum of the packet-label difference and the mean within-packet difference. Drop the negative label term $`-H(K\mid B,r,S)`$ and pay the bound above for the positive one.

For each given $`K,r,S`$, choose $`n_0`$ as the smallest nonnegative allowed photon number in that packet, shortening the first packet if needed. Its scaled origin $`X=n_0/(q_J J^2)`$ satisfies $`\mathbb E X\le e`$. Packets with $`X\gt R`$ contribute at most $`e\log_2 M/R`$ by Markov's inequality. The others contribute at most $`\mathbb E D(X)+o(1)`$ since $`D`$ is nonnegative. This expectation is at most $`A(e)`$ even for a countable mixture, by replacing all but finitely many terms with vacuum and taking the limit. Thus

```math
\begin{aligned}
\limsup_{J\to\infty} Q(\eta_J,J,E_J)
 &\le A(e)+f(2\sqrt e/M)\\
 &\quad+e\log_2 M/R .
\end{aligned}
```

Take $`R`$ to infinity first, then $`M`$. The bound applies to every sequence of admissible priors.

## Sending the packets

Choose a finite mixture in the definition of $`A(e)`$. Use a little vacuum to obtain strict mean slack if $`e\gt0`$, and approximate the frequencies by a predetermined rational schedule. For each positive $`x_i`$ send a uniform packet of $`M`$ consecutive residue-zero levels beginning at $`J\lfloor t x_i\rfloor`$. Use vacuum for $`x_i=0`$. The excess scaled cost per packet over $`x_i`$ is at most $`M/t`$, so the schedule meets the budget for all sufficiently large $`J`$.

The sender uses the corresponding number-diagonal marginal in a coherent-information code. The known schedule gives the average of the separate input rates. At fixed $`M`$, take $`J`$ to infinity to obtain the Gaussian packet differences. Then increase $`M`$ to attain each $`D(x_i)`$. Let the schedule and slack errors vanish. This proves the lower bound, including the time and photon cost of idle uses. At zero budget only vacuum is available.

## When assistance has vanishing value

The [adaptive converse](converse.md#lemma-1-an-environment-extension-valid-for-every-reference) bounds the secret-key rate by the supremum of $`H(N\mid L,r)`$. For each prior the omitted receiver term is bounded by rounding $`(B/\eta_J-r)/J`$ to estimate $`U`$. Its mean absolute error is at most $`2q_J\sqrt{e/\eta_J}`$ by the same binomial argument. Hence

```math
0\le Q_2-Q\le K_{\mathrm{key}}-Q
\le f(2q_J\sqrt{e/\eta_J}).
```

Here $`K_{\mathrm{key}}`$ denotes the two-way secret-key capacity. This uniform bound goes to zero when $`q_J\to0`$, even if the mean number lost spans many periods of length $`J`$. For example, $`q_J=J^{-1/3}`$ gives $`q_J E_J/J=eJ^{1/3}`$, so the earlier loss-quotient entropy estimate alone does not imply the equality. At fixed positive loss the bound leaves an assistance gap unresolved.

## The leading energy constant

The function $`A`$ is nondecreasing and concave by mixing schedules. It is finite and continuous at zero because $`A(e)\le f(2\sqrt e)`$ by concavity of the bound. It is continuous in the interior as well.

Suppose $`0\lt q_0\lt1/2`$. The wrapped density of $`R_v`$ has Fourier coefficients $`\exp(-2\pi^2 v k^2)`$ for integer $`k`$ by the Gaussian characteristic function. It tends uniformly to the uniform density as $`v\to\infty`$. Its entropy increases strictly with positive variance, since convolution with another wrapped Gaussian averages translates of a nonconstant density and entropy is strictly concave. The expression for $`F`$ therefore gives

```math
D(x)\lt C,\qquad
\lim_{x\to\infty}D(x)=C,\qquad
C=\log_2(\eta_0/q_0).
```

At any finite positive budget at least half of any admissible mixture lies in $`[0,2e]`$, where the continuous function $`D`$ has maximum strictly below $`C`$. Thus $`A(e)\lt C`$ and $`A(e)\to C`$ at large energy. When $`q_0=0`$, $`D(x)=F(x)`$ grows without bound, so set $`C=\infty`$. In either case a flat segment of the nondecreasing concave curve would force a permanent plateau, so $`A`$ is strictly increasing.

### Why sending occasional bright packets can be optimal

For $`q_0\lt1/2`$, the best rate per scaled photon is achieved at a positive finite packet intensity. Indeed $`Z_v`$ vanishes for $`|G_v|\lt1/2`$. Integrating the two Gaussian tails gives

```math
\mathbb E |Z_v|\le
 2\sqrt{2v/\pi}\,\exp[-1/(8v)].
```

The integer entropy bound and $`f(a)=O(a\log(1/a))`$ at small positive $`a`$ imply $`D(x)=o(x)`$ as $`x\downarrow0`$. The large-variance formula also gives $`D(x)/x\to0`$ as $`x\to\infty`$, including at $`q_0=0`$. Since the rate is positive somewhere, continuity gives a maximizer $`x_*\gt0`$ of $`D(x)/x`$. No schedule can earn more than this ratio times its mean cost. For $`0\le e\le x_*`$ the upper bound is attained in the limit by using intensity $`x_*`$ on a fraction $`e/x_*`$ of uses and vacuum on the rest. Thus $`A(e)`$ is exactly linear near zero even though the single-intensity rate divided by the budget tends to zero.

The linear segment concerns the limiting curve at fixed scaled energy. If the budget shrinks while the alphabet grows, [a second mechanism](photon-efficiency.md) can dominate. A pulse containing $`J`$ photons and a vacuum input can both leave the environment empty. The entropy of that ambiguity changes the rate per photon.

### Inverting the rate curve

Let $`E_{\min}^Q(J,R)`$ be the infimum energy for unassisted rate $`R`$ along the specified loss sequence. For $`0\lt R\lt C`$, testing the limiting capacity at scaled energies just below and just above $`A^{-1}(R)`$ gives

```math
\lim_{J\to\infty}\frac{E_{\min}^Q(J,R)}{q_J J^2}
=A^{-1}(R).
```

For $`q_0=0`$ the same bracketing gives the assisted energy constants. For $`q_0=1/2`$ the two variances coincide and the limiting unassisted rate is zero. The result concerns a specified independent cyclic phase law and pure loss. The [displacement](critical-displacement.md) and [jitter](phase-jitter.md) models have different environment states.

[Scientific overview](README.md) · [Verification](../verification/README.md#quantum-capacity-and-number-packets) · [Related work](../references/RELATED_WORK.md)
