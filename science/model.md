# Model and statistical task

## The two bond orders

Work in the one-excitation sector of an infinite bipartite chain. Cell $`j\in\mathbb{Z}`$ contains sites $`A_j`$ and $`B_j`$. The hopping Hamiltonian is

$$
H(v,w)=\sum_{j\in\mathbb{Z}}
\left(v\lvert B_j\rangle\langle A_j\rvert+w\lvert B_{j+1}\rangle\langle A_j\rvert+\mathrm{h.c.}\right).
$$

The unit-cell convention and orientation are fixed. The observer knows the mean hopping $`J=(v+w)/2`$, loss rate $`\gamma`$, and bond difference magnitude $`\delta`$. A hidden bit $`\sigma\in\lbrace +1,-1\rbrace `$ selects the hypotheses

$$
v_\sigma=J+\sigma\delta/2,
\qquad
w_\sigma=J-\sigma\delta/2.
$$

We take $`J,\gamma>0`$ fixed, and $`\delta`$ small and positive. With inverse Fourier transform proportional to $`e^{ikj}`$, the off-diagonal Bloch entry from $`A`$ to $`B`$ is $`q_\sigma(k)=v_\sigma+w_\sigma e^{-ik}`$. Its circle encloses the origin exactly when $`w_\sigma>v_\sigma`$. The two hypotheses have winding numbers 0 and −1 for the chosen orientation. Changing the orientation or using the conjugate entry flips the sign convention. The loss-displacement convention counts the corresponding rightward cell shift as +1.

## Detector and deadline

Prepare $`\lvert A_0\rangle`$ for each independent run. A detector at each lossy $`B`$ site implements the jump $`\sqrt{\gamma}\lvert\mathrm{vac}\rangle\langle B_j\rvert`$. There is no loss from $`A`$. Before the first click the unnormalized state is

$$
\lvert\psi_\sigma(t)\rangle
=e^{-itH_{\mathrm{eff},\sigma}}\lvert A_0\rangle,
\qquad
H_{\mathrm{eff},\sigma}
=H(v_\sigma,w_\sigma)-i\frac{\gamma}{2}\sum_j \lvert B_j\rangle\langle B_j\rvert.
$$

The full record at deadline $`T`$ is $`(j,t)`$ with density $`\gamma\lvert\langle B_j\mid\psi_\sigma(t)\rangle\rvert^2`$ for $`0\lt t\leq T`$, or a no-click symbol with probability $`\|\psi_\sigma(T)\|^2`$. Taking the time derivative of the survival norm shows that these probabilities sum to one. In the finite-aperture model, a click outside a symmetric window is identified as outside, with its time optionally retained. The censoring symbol is retained. The detector can always produce a coarser report by grouping outcomes.

The experimental interface supplies the above classical reports. It starts each walk from $`A_0`$ and allows no interventions during the walk. An unobserved no-click state is discarded at the deadline. All copies, late shots and censored trials are charged. A resolved site label is anchored to the calibrated unit cell, so swapping the bond strengths exchanges physical positions about the midpoint of $`B_0`$ and $`B_1`$.

## Error, samples and occupied time

Use equal priors, a target average error bounded by a fixed number below $`1/2`$, and the convention

$$
H^2(P,Q)=\int\left(\sqrt{dP}-\sqrt{dQ}\right)^2.
$$

This integral includes any atoms. For independent repeats with the same detector design, the affinity $`1-H^2/2`$ multiplies. As affinity approaches one, a fixed target error requires order $`1/H^2`$ preparations. Any constant implied by a scaling estimate can depend on the fixed $`J,\gamma`$ and target error. Time is expressed in fixed microscopic units throughout. The exact formulas keep the dimensional rates.

One shot occupies the walker from preparation until $`\min(\tau,T)`$, where $`\tau`$ is the first-click time. We account for occupied time separately from preparation count. Repeated experiments use new walkers. Adaptive cutoffs, where allowed, depend on already observed records from earlier runs. Setup, detector readout time and reset latency are outside this occupied-time model.

Next, [derive the full record and its distinguishability](first-jump.md).
