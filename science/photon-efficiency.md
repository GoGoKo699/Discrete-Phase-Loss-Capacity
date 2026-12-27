# When a rare pulse beats a bright packet

A larger phase alphabet separates neighboring protected Fock levels. With a small mean budget, one option is to concentrate the light into occasional transmissions near the quadratic energy scale. Another is to encode coherently using vacuum and the first positive protected level. Even a tiny chance that the latter leaves no trace in the loss count can dominate when the pulse is sufficiently rare.

Use the [exact cyclic model](model.md) with fixed transmissivity $`0\lt\eta\lt1`$, loss probability $`q=1-\eta`$ and mean input budget $`E`$. Take the coding limit first at each alphabet size $`J`$ and budget. There is no additional jitter or displacement. All logarithms are base two unless marked $`\ln`$.

## The transition

Let $`J\to\infty`$ and let the positive scaled budget $`e`$ go to zero at any speed. Define

```math
e=\frac{E}{qJ^2},\qquad
s=qJ\eta^J,\qquad
t=s\log_2(1/e).
```

For $`\eta\gt1/2`$, let $`a`$ be the [best packet rate per scaled photon](quantum-capacity.md#why-sending-occasional-bright-packets-can-be-optimal). In terms of the Gaussian ambiguity $`F(v)`$, the entropy of the nearest integer given the remainder of a centered Gaussian of variance $`v`$, it is

```math
a=\max_{x\gt0}\frac{D(x)}{x},\qquad
D(x)=F(\eta x)-F(q^2x/\eta).
```

**Unassisted capacity.** At fixed transmission above one half,

```math
\frac{Q(\eta,J,E)}{e}
=\max\{a,t\}+o(1+t).
```

The ratio to the larger term tends to one since $`a`$ is positive and finite. For example, any fixed positive photon budget gives $`Q\sim a E/(qJ^2)`$. The crossover occurs at a much smaller budget, where $`\log_2(1/e)`$ is comparable to $`a/(qJ\eta^J)`$. At or below half transmission, $`Q=0`$ throughout.

**Two-way entanglement and key.** For each $`\mathcal C\in\{Q_2,K\}`$ and every fixed $`0\lt\eta\lt1`$,

```math
\mathcal C=\Theta_\eta(e(1+t)),\qquad
\mathcal C\sim et\quad\text{if }t\to\infty.
```

At bounded $`t`$ the exact assisted coefficient remains open in general. The upper bound below replaces $`a`$ by $`b=\sup_{x\gt0} F(\eta x)/x`$, finite by the [small and large variance bounds](quantum-capacity.md#why-sending-occasional-bright-packets-can-be-optimal).

The packet theorem at fixed scaled budget has an absolute error tending to zero. Dividing that error by a shrinking $`e`$ can lose the whole signal. The following proof controls the overhead in proportion to the actual mean energy.

## Separate the vacuum

Write $`N=r+JU`$ for the photon number with $`0\le r\lt J`$. Conditional on $`N`$, the lost count $`L`$ is binomial with parameter $`q`$, and $`B=N-L`$ reaches Bob. The [unassisted formula](quantum-capacity.md#exact-capacity-at-finite-alphabet-size) above half optimizes

```math
\Delta=H(N\mid L,r)-H(N\mid B,r)
```

over laws with $`\mathbb E N\le E`$. The [adaptive converse](converse.md#lemma-1-an-environment-extension-valid-for-every-reference) uses just the first entropy as an upper bound after optimization.

Let $`T`$ indicate positive input number, and let $`z=J\Pr(N=J)/E`$ be the fraction of the budget spent at the first positive multiple. Expand each entropy first in $`T`$, then in the number conditional on $`T`$. Only $`L=r=0`$ leaves the vacuum ambiguous to the loss observer. The probability of a positive input in this event is

```math
w=\sum_{k\ge1}\Pr(N=kJ)\eta^{kJ}
\le es(z+\eta^J/2).
```

The second term charges at least $`2J`$ photons for each higher multiple. Given $`L,r`$, the indicator of that event with positive input suffices to recover $`T`$. Thus with binary entropy $`h_2`$,

```math
H(T\mid L,r)\le h_2(w)
\le e\big[(z+\eta^J/2)t+o(1)\big].
```

Indeed $`h_2(w)\le w\log_2(\exp(1)/w)`$ and $`s\log_2(1/s)\to0`$, uniformly controlling the extra term even for tiny $`z`$. Drop the nonpositive contribution $`-H(T\mid B,r)`$ for the upper bound. All that remains is the law conditioned on positive input, weighted by $`\Pr(T=1)`$.

## Price the packet label using the observed count

Fix an integer $`M\ge2`$. As in the [packet partition](quantum-capacity.md#arbitrary-photon-distributions), use an independent uniform integer offset $`S`$ from zero through $`M-1`$. The packet label and the estimate based on the lost count are

```math
P=\left\lfloor\frac{U+S}{M}\right\rfloor,\qquad
\widehat U=\mathrm{round}\left(\frac{L/q-r}{J}\right).
```

Form $`\widehat P`$ by substituting $`\widehat U`$ for $`U`$. The offset is only for the proof. We claim that for a constant depending only on the fixed loss,

```math
\Pr(T=1) H(P\mid L,r,S,T=1)
\le C_q e\frac{1+\log_2 M}{M}.
```

To see this, given the observation use a comparison distribution on integer errors $`j=P-\widehat P`$ proportional to $`2^{-\alpha |j|}`$, with

```math
\alpha=\log_2\left[M\left(1+\frac{J^2}{L+1}\right)\right],
\qquad Z=\frac{1+2^{-\alpha}}{1-2^{-\alpha}}.
```

Nonnegativity of relative entropy bounds the conditional entropy by the mean of $`\log_2 Z+\alpha |j|`$. This distribution concentrates near zero for small counts and pays less per step for large counts.

Fix $`N=n\ge1`$ and put $`y=n/J^2`$. Constants below may depend on $`q`$. The expected normalization cost is at most $`C(qn+1)/(MJ^2)\le C' y/M`$. Averaging $`|j|`$ over the offset counts exactly $`|U-\widehat U|/M`$ crossed boundaries on average.

For $`W=(L-qn)/(qJ)`$, the rounded error vanishes when $`|W|\lt1/2`$ and is bounded by $`2|W|`$ otherwise. It is therefore bounded both by $`4W^2`$ and by $`16W^4`$. The conditional binomial variance is $`nq\eta`$ and the fourth central moment is at most $`3(nq\eta)^2+nq\eta`$. Consequently

```math
\mathbb E[|U-\widehat U|\mid N=n]
\le C\min\{y,y^2\}.
```

- On $`L\ge qn/2`$ the factor $`\alpha`$ costs at most $`\log_2 M+\log_2(1+2/(qy))`$. Its product with the last bound is at most $`C(1+\log_2 M)y`$.
- On $`L\lt qn/2`$ the rounded error is zero for $`n\lt qJ/2`$. Otherwise bound it by $`2n/(qJ)`$, use $`\alpha\le\log_2[M(1+J^2)]`$ and the binomial lower tail $`\exp(-qn/8)`$. Since $`n\ge qJ/2`$, this part costs at most the same order.

Divide by $`M`$ for the offset average and sum over positive input numbers with their unconditional probabilities. This proves the label estimate using only a first moment of the input. The fourth moment above concerns the count at a fixed input.

## The price inside a packet

Condition on $`T=1,r,S,P`$. Let $`X=N/(qJ^2)`$, let $`x_0`$ be the smallest allowed positive scaled level in the packet, and write $`\mu`$ for its conditional mean of $`X`$. Write $`\mu'`$ for the contribution to that mean from $`N\ne J`$. Fix $`0\lt\delta\lt R`$.

**Near zero**, $`x_0\lt\delta`$. Bound the first entropy by that of the rounded error. By the fourth-moment estimate its mean absolute value is at most

```math
C\mathbb E[X^2\mid\text{packet}]
\le C\mu\left(\mu+\frac{M}{qJ}\right).
```

This uses the packet width, even for a packet shortened by omitting vacuum. Apply the [integer entropy bound](converse.md#lemma-2-a-prior-uniform-integer-estimation-bound) $`f(u)=O(u(1+\log_2(1/u)))`$ for small $`u`$. Dividing the resulting bound by $`\mu`$ gives at most

```math
C\left(\mu+\frac{M}{qJ}\right)(1+\log_2(1/\mu)).
```

Since $`1/(qJ^2)\le\mu\le\delta+M/(qJ)`$, the ratio vanishes uniformly as $`J`$ increases and then $`\delta`$ decreases. The positive lower bound on $`\mu`$ is precisely why the vacuum was removed.

**In the middle**, $`\delta\le x_0\le R`$. For large $`J`$ the level $`N=J`$ is absent, so $`\mu'=\mu`$. The [local limit](quantum-capacity.md#from-binomial-counts-to-a-local-packet) and [Gaussian comparison](quantum-capacity.md#why-uniform-packets-optimize-the-difference) give a difference at most $`D(x_0)+o(1)\le a\mu'+o(1)\mu/\delta`$, uniformly over the packet priors. For the assisted upper bound, the first entropy alone is at most $`F(\eta x_0)+o(1)`$ by the same count limit and the Gaussian integer ambiguity inequality. Only the loss observation is needed for that comparison, which works for every fixed positive transmission and loss.

**In the far tail**, $`x_0\gt R`$. The packet contains at most $`M`$ levels, so either expression costs at most $`\mu(\log_2 M)/R`$.

Expand the two nonvacuum entropies first in the packet label. Drop the subtracted label entropy and apply the label estimate. Averaging the within-packet bounds with unconditional weights sums the means to at most $`e`$ and the restricted means to at most $`e(1-z)`$. Let $`J`$ grow first, then send $`\delta`$ to zero and $`R`$ to infinity at fixed $`M`$, and finally increase $`M`$. Including the vacuum contribution gives

```math
\frac{\Delta}{e}\le zt+(1-z)a+o(1+t).
```

The adaptive upper bound has $`b`$ in place of $`a`$. The two mechanisms share one photon budget, which accounts for the maximum rather than a sum. When $`t/a`$ stays strictly above one by a fixed margin, any law attaining the unassisted optimum to vanishing relative error must have $`z\to1`$. With a fixed margin below one it must have $`z\to0`$.

## Achieving both terms

At a maximizer $`x_*`$ of the packet slope, the [fixed-budget theorem](quantum-capacity.md#when-the-alphabet-grows) gives unassisted rate tending to $`ax_*`$. Schedule that code on fraction $`e/x_*`$ of uses and send vacuum otherwise. This attains $`e(a+o(1))`$. For assisted transmission at any fixed $`\eta\gt0`$, apply the same scheduling argument to a [positive rate at quadratic energy](rate_energy.md#theorem-3-fixed-rate-photon-energy) to get a lower bound proportional to $`e`$.

For the other term consider any subsequence on which $`t`$ is bounded below by a positive constant. Then $`p=E/J=e qJ\to0`$. Use a quantum code with photon marginal supported on vacuum and $`J`$ with probabilities $`1-p,p`$. With $`\Psi(u,v)=(u+v)h_2(v/(u+v))`$ the exact coherent information is

```math
\Psi(1-p,p\eta^J)-\Psi(1-p,pq^J).
```

Only zero counts create ambiguity. As $`u\to1`$ and $`v\to0`$, $`\Psi(u,v)=v\log_2(1/v)+O(v)`$. The first term divided by $`e`$ is $`t+O(s(1+\log_2(1/s)))`$. For $`q\lt\eta`$ the second term has the same form with $`qJq^J`$ replacing $`s`$, hence contributes $`o(1+t)`$. Choosing the better of the packet schedule and this binary code attains the claimed unassisted bound. On subsequences where the pulse term tends to zero, the packet schedule alone suffices.

With two-way assistance, entangle a retained register with a uniform superposition of the position of one $`J`$-photon pulse in $`m=\lceil J/E\rceil`$ modes. All positions have the same residue in every mode. Bob measures total output number. If all photons survive, the position register shares an exact maximally entangled state of dimension $`m`$ with Alice. This [number postselection method](../references/REFERENCES.md#mele2024) gives rate

```math
\frac{\eta^J\log_2 m}{m}=e(t+o(1+t)).
```

Indeed $`m\sim1/p`$ and $`s\log_2(qJ)\to0`$. Repeat many blocks, report the successes and reserve slightly fewer than the expected number, with vanishing probability of shortage. All modes count and the mean energy is $`J/m\le E`$. The result applies to key by measuring the distilled entanglement.

## Holding the alphabet fixed

With $`J`$ fixed and $`E\downarrow0`$, define $`c_\eta`$ by the task. The capacity in each case is

```math
\mathcal C=c_\eta E\log_2(1/E)+O_{\eta,J}(E).
```

- For $`Q_2`$ and $`K`$ the coefficient is $`\eta^J/J`$.
- For $`Q`$ above half it is $`(\eta^J-q^J)/J`$. At or below half the capacity is zero.

To prove this, put $`u=\Pr(N=0)`$ and $`v=\sum_{k\ge1}\Pr(N=kJ)q^{kJ}`$. The two vacuum-indicator entropies are exactly $`\Psi(u,w)`$ and $`\Psi(u,v)`$. Each equals its small argument times $`\log_2(1/E)`$ up to $`O(E)`$, uniformly since $`u\ge1-E`$ and $`v,w\le E`$. With $`d=1-u\le E`$, each remaining entropy costs at most $`d g(E/d)\le 2E`$ by concavity of the thermal entropy, with zero cost when $`d=0`$.

Now $`w\le E\eta^J/J`$. Above half, factoring a difference of powers gives $`\eta^{kJ}-q^{kJ}\le k(\eta^J-q^J)`$, so $`w-v\le E(\eta^J-q^J)/J`$. The pulse-position and binary constructions attain the respective coefficients. Thus at fixed alphabet the right derivative above half is infinite, even though the limiting packet curve has finite slope at zero.

[Scientific overview](README.md) · [Finite block](finite-block.md) · [Checks](../verification/README.md#shrinking-budgets-and-finite-blocks)
