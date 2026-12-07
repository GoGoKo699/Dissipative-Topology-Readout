# Discrimination from the first loss

## Model and result

The chain has cells $`j\in\mathbb Z`$ with sites $`A_j`$ and $`B_j`$. An intracell hopping $`v`$ couples $`A_j`$ to $`B_j`$, and an intercell hopping $`w`$ couples $`A_j`$ to $`B_{j+1}`$. Each run starts with one walker at $`A_0`$. The only loss is a jump from each $`B_j`$ to the vacuum at rate $`\gamma`$. We fix the cell orientation, $`J>0`$, and $`\gamma>0`$. A single unknown sign $`\sigma\in\lbrace +1,-1\rbrace `$ is shared by all runs, with the two known alternatives

$$
v_\sigma=J+\sigma\delta/2,\qquad
w_\sigma=J-\sigma\delta/2 .
$$

Here $`\delta=|v-w|`$ is sufficiently small and nonzero. The detector reports the site and time of the first loss if it occurs by $`T`$, or one no-click outcome. The model uses fresh localized preparations, unperturbed evolution until a jump or a cutoff, and classical processing of the records.

Write $`P_{\sigma,T}`$ for the probability law including the no-click outcome. With the squared Hellinger convention

$$
h^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2,
$$

there are positive constants, depending on $`J`$ and $`\gamma`$, for which

$$
h^2(P_{+,T},P_{-,T})\asymp\delta^2 T^3
\qquad (0\lt T\le 1),
$$

$$
h^2(P_{+,T},P_{-,T})\asymp\delta^2\min(\sqrt T,\delta^{-1})
\qquad (1\le T\le\infty).
$$

Time is expressed in fixed microscopic units throughout. Changing the fixed crossover time $`1`$ only changes the comparison constants. Each result holds uniformly for sufficiently small $`\delta`$ and for all cutoffs in the stated regime.

For any fixed target error strictly between zero and one half, the minimum number of independent preparations at the given cutoff is of order $`1/h^2`$. A left-or-right report in a single late time window, with a third outcome for all other runs, achieves this order at large $`T`$. The window can use two fixed mirrored slabs in place of the two half-lines. At short $`T`$, recording whether the jump occurred at $`B_0`$ achieves the order. The click-time marginal, including the no-click outcome, is identical under the two signs.

## Exact record law

Set $`\Gamma=\gamma/2`$. Use the Fourier transform $`\widehat b(k)=\sum_j e^{-ikj}b_j`$ and per-momentum measure $`dk/(2\pi)`$. The two amplitudes conditioned on no jump, with their norm left unnormalized, obey

$$
\dot a=-i\overline q_\sigma b,\qquad
\dot b=-i q_\sigma a-\Gamma b,\qquad
q_\sigma(k)=v_\sigma+w_\sigma e^{-ik},
$$

with $`a(k,0)=1`$ and $`b(k,0)=0`$. Set $`r=|q_\sigma(k)|^2`$. The solution is $`b(k,t)=-i q_\sigma(k)g_t(r)`$ and $`a(k,t)=\partial_t g_t(r)+\Gamma g_t(r)`$, where

$$
\lambda_\pm(r)=\frac{-\Gamma\pm\sqrt{\Gamma^2-4r}}{2},
\qquad
g_t(r)=\frac{e^{\lambda_+t}-e^{\lambda_-t}}{\lambda_+-\lambda_-}.
$$

At a repeated root the divided difference takes the value $`t e^{-\Gamma t/2}`$. In all cases $`g_t(r)`$ is real. The probability density of a jump at site $`j`$ and time $`t`$ is $`p_\sigma(j,t)=\gamma|b_{\sigma,j}(t)|^2`$. The common survival probability is

$$
L(t)=\frac{1}{2\pi}\int_{-\pi}^{\pi}\left(
|\partial_t g_t+\Gamma g_t|^2+r|g_t|^2
\right)\,dk.
$$

Indeed $`r=v_\sigma^2+w_\sigma^2+2v_\sigma w_\sigma\cos k`$ is independent of the sign. Parseval gives $`\sum_j p_\sigma(j,t)=\gamma\int r|g_t|^2\,dk/(2\pi)=-L'(t)`$. The censoring atom is $`L(T)`$ under either sign.

Shift the origin to the gap-closing momentum $`k=\pi+u`$, and put $`x=j-1/2`$. Then

$$
q_\sigma(\pi+u)=e^{-iu/2}\left(\sigma\delta\cos(u/2)+2iJ\sin(u/2)\right),
\qquad
r(u)=\delta^2\cos^2(u/2)+4J^2\sin^2(u/2).
$$

Define the real functions on $`x\in\mathbb Z+1/2`$

```math
\begin{aligned}
E(x,t)&=\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{iux}\cos(u/2)g_t(r(u))\,du,\\
O(x,t)&=\frac{1}{2\pi}\int_{-\pi}^{\pi}e^{iux}2i\sin(u/2)g_t(r(u))\,du.
\end{aligned}
```

Conjugation and reflection in $`u`$ show that $`E`$ is real and even, and $`O`$ is real and odd. Thus $`b_{\sigma,j}=-i(-1)^j(\sigma\delta E(x,t)+JO(x,t))`$ and $`p_+(j,t)=p_-(1-j,t)`$. In particular,

```math
\begin{aligned}
p_+(j,t)-p_-(j,t)&=4\gamma\delta J\,E(x,t)O(x,t),\\
h^2(P_{+,T},P_{-,T})
&=4\gamma\int_0^T\sum_{x\in\mathbb Z+1/2}
\min(\delta^2 E(x,t)^2,J^2 O(x,t)^2)\,dt .
\end{aligned}
```

The last identity uses $`(|a+b|-|a-b|)^2=4\min(a^2,b^2)`$ for real $`a,b`$. It applies to the full censored law because the censoring atom makes a zero contribution.

## Uniform upper bounds

For bounded $`r`$, the initial conditions of $`\partial_t^2 g_t+\Gamma\partial_t g_t+r g_t=0`$ give $`g_t(r)=t+O(t^2)`$ uniformly as $`t\downarrow0`$. The two Fourier symbols in the definitions of $`E`$ and $`O`$ are bounded. Parseval and the exact identity therefore give the upper bound $`C\delta^2 T^3`$ for small $`T`$.

For $`t\ge 1`$ there are $`c,C>0`$, uniform for small $`\delta`$, such that

$$
|g_t(r(u))|\le C e^{-ct(\delta^2+u^2)}
\qquad(-\pi\le u\le\pi).
$$

To see this, on a fixed small neighborhood of $`u=0`$ the roots are real and separated, with $`-C r\le\lambda_+\le-c r`$ and $`\lambda_-\le-c`$. On the complement, $`r`$ is bounded away from zero and both roots have real parts bounded above by a negative constant. The integral representation

$$
g_t(r)=\int_0^t e^{\lambda_+(t-s)+\lambda_-s}\,ds
$$

covers repeated roots and gives the uniform bound $`t e^{-ct}`$ there. The comparability of $`r(u)`$ to $`\delta^2+u^2`$ near zero and compactness of the complement yield the claimed bound after reducing $`c`$.

The same bound implies

```math
\begin{aligned}
\sum_x E(x,t)^2&\le C t^{-1/2}e^{-c\delta^2t},\\
\sum_x O(x,t)^2&\le C t^{-3/2}e^{-c\delta^2t}\qquad(t\ge1).
\end{aligned}
```

For the second estimate the Fourier symbol for $`O`$ gives an extra factor bounded by $`C u^2`$ when squared. Parseval applies to these half-integer coefficients because multiplication by $`e^{-iu/2}`$ shifts the usual integer Fourier basis unitarily. Keeping the even term inside the exact minimum, the late-time contribution is bounded by $`C\delta^2\int_1^T t^{-1/2}e^{-c\delta^2t}\,dt`$. Together with the early-time estimate, this proves the upper bound for all $`T\ge1`$, including infinity.

## Matching detectors

### Short time

At $`j=0`$, $`E(-1/2,t)=t/2+O(t^2)`$ and $`O(-1/2,t)=t+O(t^2)`$. These follow by Fourier inversion of the two symbols with $`g_t=t+O(t^2)`$. For the event of a jump at $`B_0`$ by $`T`$, the masses $`a_+`$ and $`a_-`$ under the two signs thus satisfy $`a_+-a_-\ge c\delta T^3`$ and $`a_++a_-\le C T^3`$ at small $`T`$. Its Hellinger contribution obeys

$$
(\sqrt{a_+}-\sqrt{a_-})^2
\ge\frac{(a_+-a_-)^2}{2(a_++a_-)}
\ge c\delta^2 T^3 .
$$

### Diffusive time

Put $`D=J^2/\Gamma`$ and $`K(z)=(4\pi D)^{-1/2}\exp(-z^2/(4D))`$. For $`t`$ large and $`\nu=\delta\sqrt t`$ bounded, the following local limits hold uniformly in $`x`$ and $`\nu`$:

```math
\begin{aligned}
t^{1/2}E(x,t)&=\Gamma^{-1}e^{-\nu^2/\Gamma}K(x/\sqrt t)+o(1),\\
t O(x,t)&=\Gamma^{-1}e^{-\nu^2/\Gamma}K'(x/\sqrt t)+o(1).
\end{aligned}
```

For the proof substitute $`u=y/\sqrt t`$ in each integral. On bounded $`y`$ and $`\nu`$, $`t r(y/\sqrt t)=\nu^2+J^2 y^2+o(1)`$ and $`\lambda_+(r)=-r/\Gamma+O(r^2)`$. The fast-root contribution decays on this region, and $`\lambda_+-\lambda_-\to\Gamma`$. Extend the scaled integrands by zero outside their integration domains. The bound on $`g_t`$ gives an integrable majorant $`Ce^{-c y^2}`$ for the scaled even integral and $`C|y|e^{-c y^2}`$ for the scaled odd integral. Uniform convergence on compact $`y`$ plus these tails gives convergence in $`L^1`$ of the scaled symbols, hence uniform convergence of the Fourier integrals in their spatial argument. Convergence of the same symbols in $`L^2`$ and Parseval also gives, with $`F=\Gamma^{-1}e^{-\nu^2/\Gamma}`$,

$$
t^{1/2}\sum_xE^2=F^2\int_\mathbb R K^2+o(1),
\qquad
t^{3/2}\sum_xO^2=F^2\int_\mathbb R (K')^2+o(1).
$$

Fix a sufficiently large constant $`S_0`$. At $`T`$ large use $`S=\min(T,c_0\delta^{-2})`$, with $`c_0>0`$ fixed, and gate on $`S/2\le t\le S`$. Choose fixed $`0\lt a\lt b`$ and keep the two mirrored slabs $`a\sqrt S\le |x|\le b\sqrt S`$. For $`S\ge S_0`$ and every $`t`$ in the gate, the scaled positive slab lies in the compact interval $`[a,\sqrt 2 b]`$. Both $`K`$ and $`-K'`$ are strictly positive there. The product $`EO`$ has constant negative sign in that slab, and each magnitude is at least $`c t^{-3/2}`$. Since the number of sites is of order $`\sqrt S`$, the right-hand mass difference accumulated over the gate has magnitude at least $`c\delta`$.

The sum of the two hypotheses' gate masses, even when every site is observable, is at most

$$
C\int_{S/2}^S
\left(\delta^2 t^{-1/2}+t^{-3/2}\right)\,dt
\le C S^{-1/2}.
$$

Here $`\delta^2 S\le c_0`$. Applying the single-event Hellinger inequality from the short-time proof to the positive slab gives $`h^2\ge c\delta^2\sqrt S`$ for the trit. The two outcomes inside the gate are mirror images between the signs. Outside the gate, outside the chosen slabs, and no-click outcomes all contribute to the third symbol.

### Full half-lines in the same gate

The direction measurement may also aggregate the entire right and left half-lines inside the gate. Uniform local limits and Riemann sums on compact subintervals of $`x/\sqrt t>0`$ give

$$
t\sum_{x>0}E(x,t)O(x,t)
=F^2\int_0^\infty K(z)K'(z)\,dz+o(1)
=-\frac{F^2K(0)^2}{2}+o(1).
$$

For the first equality, compare the compact-site sums of $`E^2`$ and $`O^2`$ with their Parseval limits. The rescaled squared masses outside an arbitrarily large compact interval then tend to arbitrarily small values, uniformly for bounded $`\nu`$. Cauchy–Schwarz controls the corresponding tail of the rescaled product. The compact Riemann sums and the integrable continuum product give the displayed equality. The half-line imbalance thus has the same order and definite sign throughout the gate. The same upper bound on total gate mass proves the half-line trit's lower bound.

Finally, for cutoffs between the short-time and diffusive arguments, reuse the short-time event at a fixed smaller cutoff, retaining every other record as its complement. Hellinger distance contracts under this coarsening. On this bounded cutoff interval the asserted scale is comparable to $`\delta^2`$, and the fixed short-time event attains that order. Choosing $`\delta`$ small ensures $`c_0\delta^{-2}\ge S_0`$.

## Decision rule and preparation count

The likelihood-ratio test compares $`\prod_i p_+(j_i,t_i)`$ with $`\prod_i p_-(j_i,t_i)`$ on the clicked records. The common factors $`L(T)`$ for censored records cancel. On the trit, reflection makes the two informative outcomes swap probabilities under the two signs. The likelihood-ratio rule then takes the majority among these two symbols, with a fair tie break. The third symbol contributes no vote. Every launched run still counts.

For one preparation the Hellinger affinity is $`\rho=1-h^2/2`$. For $`n`$ independent preparations the affinity is $`\rho^n`$. The equal-prior minimum error obeys

$$
\frac{1-\sqrt{1-\rho^{2n}}}{2}
\le P_{\rm err}^{(n)}
\le \frac{\rho^n}{2}.
$$

The upper bound follows by bounding the smaller of two densities by their geometric mean. The lower bound follows from the total-variation upper bound $`\sqrt{1-\rho^{2n}}`$, obtained by applying Cauchy–Schwarz to the product of the difference and the sum of the square roots of the two densities. These bounds give the fixed-error preparation count, with constants that may depend on the error target. The matching trit reaches the same order as the full record, while the time-only record retains error one half for every $`n`$.

Continue to the [critical crossover and occupied-time law](critical-time.md).
