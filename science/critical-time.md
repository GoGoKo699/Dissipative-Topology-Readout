# Critical crossover and occupied time

This analysis uses the [first-jump record and its local limits](first-jump.md). The bond difference is $`\delta`$, and the fixed damping scale is $`\Gamma=\gamma/2`$.

## Exact crossover for the full record

For $`s>0`$, set $`T=s/\delta^2`$. The exact limit is

$$
\lim_{\delta\downarrow0}\frac{h^2(P_{+,T},P_{-,T})}{\delta}=
\frac{2}{J\sqrt\pi}
\int_0^{4s/\gamma}
z^{-1/2}e^{-z} \mathbb E[\min(1,X/z)] dz,
\qquad X\sim{\rm Gamma}(1/2,1)
$$

with the second Gamma parameter the rate. The same formula at $`s=\infty`$ gives $`4/(\pi J)`$.

For the derivation use $`t=\tau/\delta^2`$ and $`y=\delta x`$. For fixed $`\tau>0`$, the local limits give

$$
\delta^{-1}E\longrightarrow \Gamma^{-1}e^{-\tau/\Gamma}K_\tau(y),
\qquad
\delta^{-2}O\longrightarrow \Gamma^{-1}e^{-\tau/\Gamma}K_\tau'(y),
$$

where $`D=J^2/\Gamma`$ and $`K_\tau(y)=(4\pi D\tau)^{-1/2}e^{-y^2/(4D\tau)}`$. The same norm argument used for the half-line product controls the spatial tails in the Riemann sums for the minimum, bounding the minimum by its even term. For the rescaled time integral, that even bound and the short-time bound give the uniform majorant $`C\tau^{-1/2}\exp(-c\tau)`$. To include $`\tau\lt \delta^2`$, use $`\sum_x E^2\le C`$ for $`t\lt 1`$ and $`\delta^{-1}\le\tau^{-1/2}`$. Dominated convergence therefore gives

$$
\frac{4\gamma}{\Gamma^2}\int_0^s e^{-2\tau/\Gamma}\int_{\mathbb R}
\min(K_\tau(y)^2,J^2K_\tau'(y)^2) dy d\tau .
$$

Under the density proportional to $`K_\tau^2`$, $`y/\sqrt{D\tau}`$ is standard normal, and $`\int K_\tau^2=1/(2\sqrt{2\pi D\tau})`$. Substituting $`z=2\tau/\Gamma`$ yields the displayed crossover. For $`s=\infty`$ the integral without its prefactor is $`\sqrt{\pi} \mathbb E[\min(1,X/Z)]`$ for independent $`X,Z\sim{\rm Gamma}(1/2,1)`$. The ratio has density $`1/(\pi\sqrt r(1+r))`$ on $`r>0`$. Integrating $`r`$ on $`0\lt r\lt 1`$ and $`1`$ on $`r>1`$ gives $`2/\pi`$ for the expectation.

## Occupied time and adaptive cutoffs

Immediate reuse of the apparatus after detection charges $`\min(t_{\rm jump},T)`$ for each preparation. Its expectation is $`D_T=\int_0^T L(t) dt`$. For $`t\ge1`$ the same root bounds as above give

$$
c t^{-1/2}e^{-C\delta^2 t}\le L(t)\le
C t^{-1/2}e^{-c\delta^2t}.
$$

For the lower bound take momenta in a small neighborhood of zero in the shifted coordinate, so the roots are real and separated. Then

$$
a(k,t)=
\frac{-\lambda_-e^{\lambda_+ t}+\lambda_+e^{\lambda_- t}}{\lambda_+-\lambda_-}
\ge e^{\lambda_+t}.
$$

Integrating over $`|u|\le c_1/\sqrt t`$, with $`c_1`$ fixed sufficiently small, gives the lower bound. The upper bound uses $`\partial_t g_t=\lambda_+ g_t+e^{\lambda_- t}`$ and the same estimates for the modes away from zero. At small $`t`$, $`e^{-\gamma t}\le L(t)\le1`$ follows by integrating $`-\gamma L(t)\le L'(t)\le0`$. Consequently

$$
D_T\asymp T\qquad (0\lt T\le 1),
\qquad
D_T\asymp\min(\sqrt T,\delta^{-1})\qquad (1\le T\le\infty).
$$

The full lifetime also recovers the known SSH dwell-time identity. For each momentum mode let $`a=g_t'+\Gamma g_t`$ and $`g=g_t`$. Both are real, $`\dot a=-rg`$, and $`\dot g=a-\Gamma g`$. At $`\delta>0`$ the survival of every mode tends to zero. Integration of its norm derivative gives $`\int_0^\infty r g^2 dt=1/\gamma`$, and integration of the derivatives of $`a^2`$ and $`a g`$ gives $`\int_0^\infty a g dt=1/(2r)`$ and $`\int_0^\infty a^2 dt=1/\gamma+\Gamma/(2r)`$. The Brillouin-zone average of $`1/|v+w e^{-ik}|^2`$ is $`1/|v^2-w^2|`$, for example by expanding the geometric series in the smaller-to-larger hopping ratio. The resulting lifetime is

$$
D_\infty=\frac{2}{\gamma}+\frac{\gamma}{8J\delta}.
$$

The finite-cutoff crossover follows by the same rescaling as the Hellinger crossover. At $`t=\tau/\delta^2`$, the slower-root component of $`a`$ tends to $`\exp[-\tau(1+J^2y^2)/\Gamma]`$ at $`u=\delta y`$, while the rescaled probability from the $`B`$ amplitude vanishes. Gaussian integration gives

$$
\delta^{-1} L(\tau/\delta^2)\ \longrightarrow\
\frac{\sqrt{\Gamma} e^{-2\tau/\Gamma}}{2J\sqrt{2\pi\tau}} .
$$

The survival upper bound supplies the integrable majorant away from $`t\lt 1`$, and $`L(t)\le1`$ controls that short-time interval. Thus $`\delta D_{s/\delta^2}\to (\gamma/(8J))\mathrm{erf}(\sqrt{4s/\gamma})`$. The limit at infinite $`s`$ agrees with the divergent term in the exact lifetime. [Rakovszky, Asbóth and Alberti, Eq. (20)](https://doi.org/10.1103/PhysRevB.95.201407)

At any fixed $`T\ge1`$, the preparation-count bound thus corresponds to total expected occupied time of order $`\delta^{-2}`$, with one apparatus and immediate reuse. A larger time cap trades fewer preparations for more time per preparation. If every run instead reserves the full cutoff regardless of the click, the charged time per run is $`T`$.

The occupied-time lower bound also holds for an adaptive sequence of fresh preparations in this measurement model. Given a transcript so far, choose the next cutoff from the available classical record and independent random bits. Apply a fixed outcome if the policy has already stopped. The one-run result gives $`h^2(P_{+,T},P_{-,T})\le C\delta^2 D_T`$ for every $`T`$. If $`P,Q`$ are the two laws of the transcript so far and $`P_y,Q_y`$ the conditional laws of a new symbol given transcript $`y`$, the difference in squared Hellinger distance after appending that symbol is exactly

$$
\int \sqrt{dP(y)dQ(y)} h^2(P_y,Q_y).
$$

The geometric mean of the prefix densities is bounded by their arithmetic mean. Iteration therefore bounds the total squared Hellinger distance by $`C\delta^2`$ times the expected total occupied time averaged over the two signs. This argument includes a random finite stopping count by truncating after $`n`$ runs and letting $`n`$ increase. The two error probabilities change only on transcripts where the policy has yet to stop, and these probabilities vanish for almost-sure termination. A fixed error below one half requires squared Hellinger distance bounded away from zero by the total-variation inequality, hence expected occupied time at least $`c\delta^{-2}`$. The same telescoping argument yields the preparation-count lower bound with adaptive cutoffs bounded above by $`T`$, by using the uniform bound on the one-run squared Hellinger distance at $`T`$ in place of the time cost. These statements charge serial occupied time and apply to the prescribed fresh-input jump interface.
