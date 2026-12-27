# What photon loss changes

The [model](model.md) has one noisy optical mode per channel use. Its phase is chosen uniformly from $`J`$ equally spaced angles, independently on each use, and a fraction $`1-\eta`$ of its photons is lost. The alphabet is known in the agreed phase convention; the realized phase is unavailable. All physical input photons count, including any carrier used to make the phase branches distinguishable.

The [rate–energy theorem](rate_energy.md) fixes the desired number of ebits or secret bits per physical use. Its conclusion is a minimum-energy order, with constants depending on the fixed transmissivity and target rate. It gives no common constant for all losses or for rates approaching the pure-loss endpoint.

## Protection without loss

A cyclic phase twirl keeps coherence between number states whose photon numbers differ by a multiple of $`J`$. In particular, the states

```math
|0\rangle,\ |J\rangle,\ |2J\rangle,\ldots
```

form a noiseless subspace. A geometric distribution on these levels encodes entropy $`g(E/J)`$ at mean photon number $`E`$. The environment sees only the number residue, so the [lossless converse](rate_energy.md) gives the same upper bound. Increasing the alphabet size stretches the energy separation between logical levels linearly.

This protection uses a property of the exact cyclic alphabet. Additional phase errors outside that alphabet change the action on the protected coherence.

The [phase-jitter theorem](phase-jitter.md) identifies the relevant part of that change. Fixed loss leaves a bounded uncertainty in the quotient at quadratic energy. Phase harmonics of bounded order can protect coherence within that uncertainty. If the only surviving harmonic moves to higher order, reaching its Fock-level separation requires more energy even when the phase-only capacity remains positive.

## The information carried away by lost photons

Suppose the input contains $`n`$ photons. The loss environment's photon count has the binomial law

```math
L\mid N=n\sim\mathrm{Bin}(n,1-\eta).
```

The rescaled count $`L/(1-\eta)`$ is an unbiased estimate of $`n`$, with conditional mean-squared error

```math
\mathbb E\!\left[
\left(N-\frac{L}{1-\eta}\right)^2\middle|N=n
\right]
=\frac{\eta n}{1-\eta}.
```

The twirl environment also carries the residue $`N\bmod J`$. Given both labels, possible input numbers lie on a lattice of spacing $`J`$. When the count uncertainty is small compared with that spacing, little uncertainty remains about the lattice index. The [converse](converse.md) turns this observation into an entanglement bound by measuring those environment labels in a squashing extension.

This measurement is a mathematical construction in an upper-bound proof. Neither communicating party receives the lost-photon count or the hidden phase. For every input purification, including those with nonorthogonal reference vectors, the remaining conditional entanglement is bounded by the classical posterior entropy

```math
H(N\mid L,N\bmod J).
```

A rounded estimator of the lattice index has mean-squared error at most $`4\eta E/((1-\eta)J^2)`$. Its entropy consequently vanishes when $`E/J^2`$ vanishes. The argument conditions on $`N`$ before taking expectations, so it never subtracts infinite photon-number second moments. Rare bright pulses and an infinite number variance are covered whenever the mean energy is finite.

The established energy-constrained squashed-entanglement theorem extends the bound to arbitrary adaptive two-way protocols. Its application is a weak converse for asymptotically reliable communication. [Davis–Shirokov–Wilde](../references/REFERENCES.md#dsw2018)

## A carrier that attains the energy order

For the lower bound, choose a fixed finite-Fock data subspace large enough to support the desired pure-loss reverse-hashing rate. The transmitter displaces the data before sending it. In each phase branch, displacement covariance of pure loss produces a translated and rotated copy of the same finite-cutoff loss output.

The [recovery construction](recovery.md) uses reciprocal maps for these finitely many subspaces. A successful outcome identifies its branch and restores the pure-loss data state exactly, including any entanglement with a reference. There is also an inconclusive outcome. Its probability is included in the achieved rate.

For output carrier amplitude $`A=aJ`$, branches with circular index separation $`h`$ have displacement separation

```math
d_h=2aJ\sin\frac{\pi h}{J}\ge4ah,
\qquad 1\le h\le J/2.
```

Finite-Fock overlaps are bounded by a fixed polynomial times a Gaussian in this separation. There are at most two branches at each circular separation. Summing these overlaps gives a bound independent of $`J`$, so one fixed choice of $`a`$ makes the success probability as close to one as the chosen rate requires.

The input carrier energy is $`a^2J^2/\eta`$. The data energy and cutoff can both remain fixed as $`J`$ grows. Reverse hashing of accepted pairs then attains every fixed rate below the pure-loss endpoint. This gives a matching sufficiency statement under the same energy convention as the converse.

A [quantitative example](../verification/README.md#fixed-loss-carrier-example) uses $`\eta=0.7`$, the three-level data law $`p=(4,2,1)/7`$, and $`a=1.2`$. Its exact energy is

```math
E=\frac47+\frac{72}{35}J^2.
```

The analytic uniform recovery bound evaluates to about $`0.98908`$ success, yielding a rate bound of about $`0.67606`$ ebits per attempted use. The verification page gives the exact bounding expression, its numerical evaluation and the finite Gram-matrix checks separately. These constants illustrate a feasible code; they are not optimized energy constants.

## Relation to phase-estimation limits

Lossy optical metrology already gives a phase quantum Fisher information ceiling proportional to mean photon number. Escher, de Matos Filho and Davidovich derive $`F_Q\le4\eta E/(1-\eta)`$, explaining why fixed loss removes Heisenberg scaling at high energy. [Escher2011](../references/REFERENCES.md#escher2011)

The communication theorem establishes a corresponding optimal energy requirement for maintaining entanglement or secret key. Its converse allows encodings that never estimate the phase, and its lower bound preserves unknown quantum data during successful branch recovery. This operational statement requires both the conditional-entropy proof and a compatible communication construction. The metrological scaling, the squashed-entanglement framework and reciprocal-state discrimination remain established ingredients.

## Finite alphabets and the continuous limit

For every fixed finite alphabet size, the [achievability theorem](rate_energy.md) reaches any rate below the pure-loss two-way endpoint as the input energy is increased. The pure-loss upper bound therefore gives

```math
\sup_{E\lt\infty}Q_2(\eta,J,E)
=\sup_{E\lt\infty}K(\eta,J,E)
=C_\eta,
\qquad C_\eta=-\log_2(1-\eta).
```

At every fixed finite energy, the converse instead implies that both capacities tend to zero as $`J`$ grows. For either capacity $`\mathcal C\in\{Q_2,K\}`$, the two iterated limits satisfy

```math
\lim_{J\to\infty}\lim_{E\to\infty}
\mathcal C(\eta,J,E)=C_\eta,
\qquad
\lim_{E\to\infty}\lim_{J\to\infty}
\mathcal C(\eta,J,E)=0.
```

Uniform continuous phase randomization measures photon number and prepares the corresponding diagonal state. Composing it with loss remains entanglement breaking, so its two-way entanglement and secret-key capacities vanish. The quadratic energy law quantifies the growing cost that is suppressed by taking an unconstrained-energy limit at each finite alphabet size.

The convergence here concerns the stated energy-constrained capacities. No unconstrained diamond-norm convergence or interchange of the two limits is assumed.

## What the threshold means operationally

For finite $`J`$, positive transmissivity and every positive mean-energy budget, a strictly positive two-way rate is possible. A finite-energy successful construction can be used on a fixed fraction of channel uses and vacuum sent on the others. The fraction counts in both rate and energy. The [positive-rate corollary](rate_energy.md) makes this precise.

Thus quadratic energy is necessary to keep a specified positive rate as the alphabet grows. A smaller energy budget permits a rate that vanishes with $`J`$. The theorem permits such duty cycling in its converse and does not impose a photon-number cutoff or a per-history energy cap on general protocols.

## The crossover at linear energy

If the transmitter uses a known input number residue, measuring the received residue reveals the number of lost photons modulo the alphabet size. The only unresolved part of that count is its integer quotient. A mean-photon bound controls the entropy of the quotient, even for input distributions with infinite variance.

At $`E=eJ`$, there are three regimes. If $`Jq_J\to0`$, the capacities approach the lossless value $`g(e)`$. If $`Jq_J\to\lambda`$ for finite positive $`\lambda`$, the Poisson loss count carries partial information about the encoded index. The resulting posterior entropy gives the exact optimized limit. If $`Jq_J\to\infty`$, the same linear photon budget gives a vanishing rate by the lost-count converse. [Critical crossover proof](critical-crossover.md)

## Beyond a bounded number of lost photons

When $`Jq_J\to\infty`$, choose the budget $`e q_JJ^2`$. Two neighboring allowed levels differ by $`J`$ photons, so the means of their loss counts differ by $`q_JJ`$. At input number near $`x q_JJ^2`$, the standard deviation of that count is about $`q_JJ\sqrt{\eta_J x}`$. Thus a loss count can locate the input on the scale of a few lattice steps even though many photons are lost. The received count has the same fluctuations but a larger spacing of its means when more than half the light gets through.

The [packet theorem](quantum-capacity.md) expresses the rate as the difference of the corresponding integer ambiguities. For vanishing loss, the receiver ambiguity goes to zero. At fixed partial loss below one half, it persists and has to be subtracted. A predetermined schedule can concentrate energy into brighter transmissions, so the limiting capacity uses the best average of packet rates at the stated mean cost.

## Two ways to spend a small budget

With fixed loss below one half, very dim signals on every use can reveal too much to the environment. A known schedule of bright packets avoids that problem by keeping adjacent number levels partly indistinguishable on the active uses. Even with just one photon on average, this achieves a rate of order $`1/J^2`$.

A different strategy makes the *location* of a pulse carry information. At a fixed alphabet size, spreading one protected pulse across more slots increases the number of bits available whenever no photon is lost. That gain grows logarithmically with the number of slots. As the alphabet grows, the chance of avoiding loss falls exponentially. The [shrinking-budget theorem](photon-efficiency.md) shows where the logarithmic gain catches up. A known schedule of active transmissions and a coherent superposition of potential pulse locations therefore have different efficiencies.

## Boundaries of the result

The exact phase atoms, their independence across uses and the known alphabet are part of the channel. A phase common to many uses creates a memory channel with different protected subspaces and different capacities. A separately transmitted noiseless reference or additional optical degree of freedom also changes the resource model.

Local operations are unrestricted. The carrier energy is fully counted, while the implementation time, local laboratory energy, control precision and gate complexity of the non-Gaussian recovery are not optimized. The code is an existence construction for the stated capacity model. Its robustness to continuous perturbations of the phase alphabet remains a separate question.

At transmission of one half or less, unassisted quantum capacity is zero. Two-way communication can still achieve a positive rate for any finite alphabet, positive transmission and positive mean energy. Its exact fixed-loss capacity at finite energy remains open here.
