# Sending 1,400 qubits in 4,000 optical modes

For two equally likely phase shifts, zero and half a turn, and 75% transmissivity, the [vacuum and two-photon example](quantum-capacity.md#exact-capacity-at-finite-alphabet-size) gives 0.5650066 qubits per mode in the coding limit. How many modes suffice for an unknown quantum register with a specified error?

**Finite guarantee.** A fixed encoder and decoder send 1,400 qubits through 4,000 independent uses of this channel. Every encoded input has exactly 4,000 photons in total. For every joint input state of the register and an untouched reference, the trace distance between actual and ideal outputs is below $`4\times10^{-5}`$, using half the trace norm. This gives 0.35 qubits per attempted mode without feedback, initial shared entanglement, a common random seed or discarded blocks.

The argument proves existence using [random subspace decoupling](../references/REFERENCES.md#hhwy2008). It does not provide an efficient circuit. The receiver never accesses the loss environment.

## A fixed photon sector

Set $`n=4000`$. Use the span of strings with exactly half the slots holding two photons and the rest vacuum. Both phase rotations act as the identity on every slot of this subspace. Its dimension and the price of restricting to it are

```math
d=\binom{n}{n/2},\qquad C=2^n/d\lt80.
```

Let $`W`$ be the pure-loss isometry on that space to Bob and the environment, denoted by $`B,F`$. The uniform input $`I_d/d`$ is bounded in positive operator order by $`C`$ times the product of equal vacuum and two-photon mixtures. The two marginal outputs of that product are diagonal with one-mode probabilities for counts zero, one and two given by

```math
p=(17,6,9)/32,\qquad r=(25,6,1)/32
```

for Bob and the environment respectively. In an active slot, both photons reach Bob with probability $`9/16`$, exactly one with probability $`6/16`$ and neither with probability $`1/16`$. Averaging with a vacuum slot gives the two laws above.

## Count tails for the balanced input

For the proof, project onto the following two sets of Fock strings, with $`p^n,r^n`$ denoting product probabilities.

```math
\begin{aligned}
-\log_2 p^n(b)&\ge n(H(p)-0.043),\\
-\log_2 r^n(f)&\le n(H(r)+0.147).
\end{aligned}
```

Write $`V=(\Pi_B\otimes\Pi_F)W`$, $`\Omega=V(I_d/d)V^\dagger`$ and $`\delta=1-\mathrm{Tr}\,\Omega`$. The receiver projection removes strings with too large a probability. The environment projection retains a set of limited size. In particular,

```math
\begin{aligned}
\mathrm{Tr}(\Omega_B^2)&\le C\,2^{-n(H(p)-0.043)},\\
\mathrm{rank}(\Omega_F)&\le 2^{n(H(r)+0.147)}.
\end{aligned}
```

For the first inequality, tracing over the projected environment gives a positive operator bounded above by the marginal without that projection. Apply the product input comparison and use $`\mathrm{Tr}\,\Omega_B\le1`$. The second inequality follows by summing the product probabilities of the retained strings.

To estimate the tails directly, fix any balanced input word. For either marginal law $`A=p,r`$, set $`y_i=-\log_2 A_i`$ and let $`a_i=2A_i-\delta_{i0}`$ be the active-slot probabilities, using the Kronecker delta. Half the outputs have deterministic information $`y_0`$. The other half are independent with law $`a`$ on the three values $`y_i`$. For a deviation of $`u`$ bits per mode, exponential Markov bounds the probability by $`\exp(nG)`$, where

```math
\begin{aligned}
G={}&\tfrac12\ln\left(\sum_{i=0}^2 a_i
   \exp(\theta(y_i-y_0))\right)\\
&-\theta(H(A)-y_0)-|\theta|u.
\end{aligned}
```

Use $`(\theta,u)=(-0.5,0.043)`$ for the lower tail at Bob and $`(0.15,0.147)`$ for the upper tail at the environment. The [finite arithmetic](../verification/README.md#shrinking-budgets-and-finite-blocks) gives exponents below $`-0.0111`$ for both. They are the same for every balanced word. A union bound gives

```math
\delta\le 2\exp(-44.4)\lt1.05\times10^{-19}.
```

## Decouple a larger code first

Choose $`k=2^{1401}`$ orthonormal columns of a Haar unitary in the input space as the encoder. Feed in half of a maximally entangled state of dimension $`k`$ with reference $`R`$. For now apply the projected map $`V`$ and trace out Bob to obtain a subnormalized state $`X`$ on $`RF`$. Write $`\pi_R=I_k/k`$. The Haar average is $`\pi_R\otimes\Omega_F`$.

Here is the variance calculation for the projected map, following [Hayden, Horodecki, Winter and Yard](../references/REFERENCES.md#hhwy2008). Put $`b_2=\mathrm{Tr}(\Omega_B^2)`$ and $`f_2=\mathrm{Tr}(\Omega_F^2)`$. For the full set of columns $`u_i`$ define

```math
Y_{ij}=\mathrm{Tr}_B\left(V|u_i\rangle\langle u_j|V^\dagger\right).
```

The mean of two copies of the projector onto a uniform unit vector is the sum of identity and swap divided by $`d(d+1)`$. Contracting with the environment swap gives $`\mathbb E\,\mathrm{Tr}(Y_{ii}^2)=d(b_2+f_2)/(d+1)`$. Summing $`\mathrm{Tr}(Y_{ij}Y_{ji})`$ over all $`d^2`$ pairs gives $`d^2b_2`$ by completeness of the columns. Thus each off-diagonal pair has expectation $`(d^2b_2-df_2)/(d^2-1)`$. For the first $`k`$ columns, the blocks of $`X`$ are $`Y_{ij}/k`$. Subtracting the squared norm of the mean yields

```math
\begin{aligned}
\mathbb E\left\|X-\pi_R\otimes\Omega_F\right\|_2^2
&=\frac{(db_2-f_2)(kd-1)}{k(d^2-1)}\\
&\le b_2,
\end{aligned}
```

since $`k\le d`$. Both states are supported on the reference times the support of $`\Omega_F`$. Cauchy–Schwarz and $`H(p)-H(r)\gt0.565`$ bound the expected trace norm by

```math
\begin{aligned}
\sqrt{k\,\mathrm{rank}(\Omega_F)b_2}
&\le\sqrt{80\cdot2^{1401-4000(0.565-0.190)}}\\
&\lt1.13\times10^{-14}.
\end{aligned}
```

The actual channel uses $`W`$. For a projected pure vector of discarded weight $`h`$, the trace norm change of its unnormalized density operator is at most $`2\sqrt h`$, by expanding the difference of the two outer products. Partial trace contracts the norm. The mean discarded weight is $`\delta`$ because the mean input is uniform. Undoing projection therefore costs at most $`2\sqrt\delta`$ on average. Normalizing $`\Omega_F`$ separately costs $`\delta`$. Some fixed encoder consequently achieves

```math
\left\|\rho_{RF}-\pi_R\otimes
\frac{\Omega_F}{1-\delta}\right\|_1
\le\varepsilon=6.5\times10^{-10}
```

on the actual channel. This is a statement about transmission of half of one maximally entangled state so far.

## Protect every reference input

By the [trace distance bound on root fidelity](../references/REFERENCES.md#fvdg1998) and [Uhlmann's theorem](../references/REFERENCES.md#hhwy2008), an isometry on Bob's system takes the joint purification to overlap at least $`1-\varepsilon/2`$ with a maximally entangled pair times a purification of the normalized environment state. Choose the overall phase for real overlap. Absorb that last purification vector into the choice of basis for the discarded registers. One Kraus operator $`A_0`$ of the complete encoded and decoded channel then satisfies

```math
\mathrm{Re}\,\mathrm{Tr}(A_0)/k\ge1-\varepsilon/2.
```

Because $`A_0`$ is a contraction, $`I-(A_0+A_0^\dagger)/2`$ is positive. At least half its eigenvalues are at most $`\varepsilon`$ by the trace bound. Choose a subspace of those eigenvectors of dimension $`k/2=2^{1400}`$. For every state $`\sigma`$ there, $`\mathrm{Re}\,\mathrm{Tr}(\sigma A_0)\ge1-\varepsilon`$. This is a lower bound on the purification overlap for every input entangled with a reference. The pure-state trace distance is at most $`\sqrt{2\varepsilon}\lt4\times10^{-5}`$. Discarding ancillary registers and mapping any leakage back into the chosen subspace by a trace-preserving operation can only reduce that distance. Mixed joint inputs follow by purification.

The single extra logical qubit used in the larger code pays for the uniform guarantee. The fixed input sector still enforces the exact photon budget on every superposition.

[Scientific overview](README.md) · [Photon efficiency](photon-efficiency.md) · [Checks](../verification/README.md#shrinking-budgets-and-finite-blocks)
