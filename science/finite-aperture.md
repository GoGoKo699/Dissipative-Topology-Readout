# Detection through a finite aperture

Take the same two bond assignments, calibrated start, and B-site loss as in the [first-jump model](first-jump.md). Write $J=(v+w)/2$, $\delta=|v-w|>0$, and $\Gamma=\gamma/2$. In a symmetric detector aperture

$$
A_W=\lbrace x=j-1/2:j\in\mathbb Z,\ |x|\le W\rbrace ,
$$

the receiver sees the loss site and may retain its timestamp. The receiver can detect an outside click or even keep its time, but receives no spatial label from outside the aperture. These outside reports have identical laws under the two hypotheses. The no-click atom at cutoff $T$ also has the same mass. Each prepared walker counts once.

Use $h^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2$. Keep fixed positive $J,\gamma$, and measure the inequalities on $T,W,\delta$ below in fixed microscopic units. With $\delta$ small enough and $T\ge\max(T_0,W^2)$, uniformly for $1\le W\le \delta^{-1}$, define

$$
\ell=1+\log_+\frac{\min(T,W/\delta)}{W^2},
\qquad \log_+(y)=\max(0,\log y).
$$

| Receiver at sites in $A_W$ | Squared Hellinger distance |
| --- | --- |
| Site only | $\Theta(\delta^2 W)$ |
| Site and exact time | $\Theta(\delta^2 W\ell)$ |
| Site and one of $K$ time labels | $\Theta(\delta^2W\min(K,\ell))$ for the best partition |

The constants and the fixed $T_0$ may depend on $J,\gamma$. The upper bound for $K$ labels permits any measurable partition and applies even if it is chosen separately for each site. A common partition into dyadic time intervals and one remainder label attains the lower bound. Taking integer or half-integer $W$ is unnecessary.

For a fixed nonempty aperture of $m$ sites and $L_\delta=\min(T,\delta^{-1})\to\infty$, there is an exact leading coefficient

$$
h^2_{\rm time}
\sim \frac{2m}{\pi J^2}\,\delta^2\log L_\delta .
$$

Pooling the times of the same clicks gives $h^2_{\rm site}=\Theta(\delta^2)$. By the product-record testing bounds, the timestamp gain is a matching logarithmic reduction in the required preparation count at fixed error. The timestamp law follows from a range of late times extending to order $W/\delta$, which is shorter than the full-line time scale of order $\delta^{-2}$ when $\delta W$ is small.

## Exact even and odd kernels

Use the Fourier convention $q_h(k)=v+w e^{-ik}$, where $h=\pm1$ labels $v=J+h\delta/2$, $w=J-h\delta/2$. Put $k=\pi+u$ and

$$
r=\delta^2\cos^2(u/2)+4J^2\sin^2(u/2).
$$

For each $r$, define $g(t,r)$ by $\partial_t^2g+\Gamma\partial_tg+rg=0$, $g(0,r)=0$, and $\partial_tg(0,r)=1$. At $x=j-1/2$, set

$$
\begin{aligned}
E(x,t)&=\int_{-\pi}^{\pi}\frac{du}{2\pi}\,e^{iux}\cos(u/2)g(t,r),\\
O(x,t)&=\int_{-\pi}^{\pi}\frac{du}{2\pi}\,e^{iux} 2i\sin(u/2)g(t,r).
\end{aligned}
$$

Both kernels are real. $E$ is even in $x$, and $O$ is odd. The B amplitude equals $-i(-1)^j[h\delta E(x,t)+J O(x,t)]$. Consequently the two hypotheses exchange the probabilities of mirror sites at every time. The resolved-site records contribute all the Hellinger distance, and

$$
h^2_{\rm time}=4\gamma\int_0^T
\sum_{x\in A_W}\min(\delta^2E(x,t)^2,J^2 O(x,t)^2)\,dt .
\tag{1}
$$

For a time bin $B$ at a single site, let $I_E=\int_B E^2dt$, $I_O=\int_B O^2dt$, and $I_C=\int_B EO\,dt$. The two probabilities have sum $2\gamma(\delta^2 I_E+J^2 I_O)$ and difference $4\gamma\delta J I_C$. Thus the bin's Hellinger contribution is comparable, up to fixed positive constants, to

$$
\delta^2\,\frac{I_C^2}{\delta^2 I_E+J^2 I_O}.
\tag{2}
$$

Zero-mass terms contribute zero. Formula (2) retains the sign of $EO$ until after time integration. That order matters for the site-only lower bound.

## Bounds on the Fourier integrals

Write $D=J^2/\Gamma$ and $K_t(x)=(4\pi Dt)^{-1/2}e^{-x^2/(4Dt)}$. For $t\ge1$ and $\delta^2t$ bounded, the estimates

$$
\begin{aligned}
E(x,t)&=\Gamma^{-1}e^{-\delta^2t/\Gamma}K_t(x)+O(t^{-3/2}),\\
O(x,t)&=\Gamma^{-1}e^{-\delta^2t/\Gamma}\partial_x K_t(x)
       +O(|x|t^{-5/2})
\end{aligned}
\tag{3}
$$

hold uniformly for $|x|/\sqrt{t}$ bounded. The absolute-error factor $|x|$ in the second line gives relative accuracy even at a fixed site close to the aperture center. In addition, for each nonnegative integer $N$, some constants $C_N,c>0$ give, when $t\ge1$,

$$
\begin{aligned}
|E(x,t)|&\le C_Nt^{-1/2}(1+|x|/\sqrt t)^{-N}e^{-c\delta^2t},\\
|O(x,t)|&\le C_Nt^{-1}(1+|x|/\sqrt t)^{-N}e^{-c\delta^2t},\\
|O(x,t)|&\le C_0|x|t^{-3/2}e^{-c\delta^2t}.
\end{aligned}
\tag{4}
$$

On $0\le t\le1$, both kernels are bounded by $C_N(1+|x|)^{-N}$.

To prove these facts, write $g$ as the divided difference of $e^{t\lambda}$ at the roots $\lambda_\pm=(-\Gamma\pm\sqrt{\Gamma^2-4r})/2$, including the continuous value when the roots coincide. In a fixed neighborhood of $u=0$, choose $\delta$ and the neighborhood small enough for separated roots. Then $r=\delta^2+J^2u^2+O(\delta^2u^2+u^4)$ and the slow root is $-r/\Gamma+O(r^2)$. The slow-root prefactor is $\Gamma^{-1}+O(r)$, and the fast root gives an exponentially small term. In this neighborhood replacing $g$ by $\Gamma^{-1}e^{-(\delta^2+J^2u^2)t/\Gamma}$ has an error bounded by

$$
C\bigl[(\delta^2+u^2)+t(\delta^2+u^2)^2\bigr]
e^{-c(\delta^2+u^2)t}+Ce^{-ct}.
$$

Outside the neighborhood the two roots lie uniformly in the open left half-plane. There the divided difference is $O(t e^{-c t})$, including at a double root. Its fixed-order $u$ derivatives are polynomially bounded times a strictly decaying exponential. One can differentiate the $2\times2$ first-order system for $g,\partial_tg$ using iterated Duhamel integrals and its uniform exponentially bounded propagator. Gaussian integration proves the first line of (3). In the odd integral use $|\sin(ux)|\le |ux|$, replacing $2\sin(u/2)$ by $u$ with error $O(|u|^3)$. This proves the second line and the last bound in (4).

For the other bounds in (4), a derivative of the slow exponential costs at most a factor $C\sqrt t$ in the Gaussian integrals after reducing the Gaussian exponent by a fixed constant. The first derivative of its exponent in $u$ is $O(t|u|)$, and subsequent derivatives of the root are bounded. The sine multiplier gives a factor $t^{-1/2}$, or loses this factor when a derivative falls on it and saves one derivative of the exponential. Hence the $L^1$ norms of the $N$th derivatives of the even and odd symbols are bounded respectively by $C_N t^{(N-1)/2}e^{-c\delta^2 t}$ and $C_N t^{(N-2)/2}e^{-c\delta^2 t}$. Integration by parts gives (4). The two symbols and their derivatives are antiperiodic in $u$; the boundary terms vanish since $x$ is half-integer. For $t\le1$, the same integrations use uniform derivative bounds on the matrix exponential over a compact time interval.

## Pooling the times

For the bin $[0,T]$ at a given site, (4) shows $|I_C|\le C/(1+|x|)$. For example, for $|x|\ge1$, use the spatial decay factors in (4) up to $t=x^2$ and integrate the product of the first two temporal bounds after $x^2$. Also $I_O\ge c/(1+|x|)^2$ uniformly on $A_W$. For large $|x|$, (3) on $x^2/2\le t\le x^2$ gives $O$ of order $|x|^{-2}$ in magnitude. This interval lies within the cutoff and has $\delta^2t\le1$. At the bounded set of remaining sites, the $\delta=0$ kernel $O$ has a nonzero time Taylor coefficient from the unique shortest hopping path from the launch site. Continuity yields the same positive lower bound on its integrated square for small $\delta$. Substituting these bounds in (2) gives $h^2_{\rm site}\le C\delta^2W$.

For a lower bound at large positive $x$, the integrated product $I_C$ is negative and $|I_C|\ge c/x$, uniformly when $x\le W$. On $[x^2/2,x^2]$, the local limits give a negative integral of magnitude at least $c/x$. Fix small $\varepsilon>0$ and large $M>1$. On $[\varepsilon x^2,\min(T,Mx^2)]$ both leading kernels have fixed respective signs, with uniform relative errors for large $x$ by (3), because $t/x^2$ lies in the compact interval $[\varepsilon,M]$ and $\delta x\le1$. The early tail up to $\varepsilon x^2$ contributes at most $C_N\varepsilon^{(N-1)/2}/x+O(x^{-N})$ by (4) with $N\ge2$. The late tail after $Mx^2$ has absolute integral at most $C/(Mx)$ by the first and third bounds of (4). Choose the tails smaller than half the lower bound on $[x^2/2,x^2]$. This proves the signed-overlap bound. From (4),

$$
I_O\le C/x^2,\qquad
\delta^2 I_E\le C\delta^2\bigl(1+\log_+(1/(\delta x)^2)\bigr)\le C'/x^2 .
$$

For the second estimate, use the spatial decay up to $x^2$, integrate $t^{-1}e^{-c\delta^2 t}$ afterwards, then use boundedness of $y^2\log(1/y)$ for $0<y\le1$. Formula (2) now gives a contribution at least $c\delta^2$ from each large positive $x$, and reflection gives the same for negative $x$.

For bounded $W$, it suffices that the overlap at $x=1/2$ stays away from zero. At $\delta=0$ and $T=\infty$ this site has a strictly negative overlap. Its even Fourier weight in the time integral is $\cos^2(u/2)$, and its odd weight is $-2\sin^2(u/2)$. For positive $r,r'$, integration of the two differential equations gives

$$
\int_0^\infty g(t,r)g(t,r')\,dt
=\frac{2\Gamma}{(r-r')^2+2\Gamma^2(r+r')}>0 .
$$

Indeed, integrating derivatives of $g(t,r)g(t,r')$, $g'(t,r)g(t,r')$, and $g'(t,r)g'(t,r')$ leaves the boundary value $g'(0,r)g'(0,r')=1$. The double Fourier integral for the overlap is absolutely integrable before exchanging the time and momentum integrals. At large times the absolute integrals of the weighted Fourier factors are $O(t^{-1/2})$ and $O(t^{-3/2})$ respectively. The opposite signs of the two weights and the positive time kernel prove strict negativity. The uniform integrable bound on $E(1/2,t)O(1/2,t)$ gives the same nonzero overlap for $T\ge T_0$ and sufficiently small $\delta$. The denominator in (2) remains bounded, since $I_O$ is bounded and $\delta^2 I_E=O(\delta^2[1+\log(1/\delta)])$. This proves the pooled lower bound for every aperture in the stated regime.

## Exact and coarse timestamps

For the exact-time upper bound, the portion $t\le W^2$ in (1) is at most $C\delta^2 W$ by Plancherel and the full-record upper bound. From $W^2$ to $\min(T,W/\delta)$, sum $\delta^2 E^2$ over the aperture using (4) to get $C\delta^2 W/t$. After $W/\delta$, use $J^2 O^2$ to get $CW^3/t^3$, whose integral is $O(\delta^2W)$.

The pooled bound supplies the exact-time lower bound when $\ell$ is bounded. For the logarithmic portion, take $t$ from $aW^2$ to $\min(T,bW/\delta)$, with $a$ large and $b$ a fixed positive constant. On the sites $W/4\le |x|\le W$, (3) bounds $|E|$ below by $ct^{-1/2}$ and $|O|$ below by $c|x|t^{-3/2}$. Here $|x|/\sqrt t$ and $\delta^2t$ are bounded, and $a$ can ensure the relative errors are small. On this time range each minimum in (1) is at least $c'\delta^2/t$. There are $\Theta(W)$ contributing sites, even when $W$ is bounded. Integration gives the lower bound, with shortening the time range by fixed factors changing the logarithm by at most a fixed constant.

For coarse timestamps, refine any $K$-bin partition at the endpoints of the time range $[aW^2,\delta^{-2}]$. Hellinger distance can only increase under this refinement. The contribution before $aW^2$ is at most $C\delta^2W$ by the full-record upper bound, and the contribution after $\delta^{-2}$ is bounded by integrating $CW^3/t^3$, giving at most $C\delta^2W$ by $\delta W\le1$. If the middle range is empty, the first bound covers everything. Otherwise on its time range $|E O|\le C|x|t^{-2}$ and $O^2\ge c x^2t^{-3}$ from (3) and (4). For an arbitrary measurable bin $B$ within this range,

$$
\frac{(\int_B t^{-2}dt)^2}{\int_B t^{-3}dt}\le2.
$$

Indeed $y=1/t$ transforms the numerator to the squared measure of a set on the positive half-line. Its first moment, which is the denominator, is minimized by an interval starting at zero with the same measure. By (2), each middle-range bin contributes at most $C\delta^2$ per site. Summing and also using the exact-time upper bound gives $C\delta^2 W\min(K,\ell)$.

For a matching partition, within $[aW^2,\min(T,bW/\delta)]$, keep up to $K-1$ full dyadic intervals $[u,2u]$ as separate bins and pool the remainder. On each interval and each site $W/4\le |x|\le W$, (3) and (4) give $|I_C|\ge c|x|/u$ since the integrand has fixed sign. They also give $I_O\le Cx^2/u^2$ and $I_E\le C$. Since $u\le bW/\delta$, one has $\delta^2\le Cx^2/u^2$. Formula (2) gives a contribution at least $c\delta^2$ per retained dyadic bin per site. There are at least a constant multiple of $\ell$ available dyadic bins whenever $\ell$ exceeds a sufficiently large constant. The pooled lower bound applies for $K=1$ or bounded $\ell$. This completes the best-partition comparison.

## Fixed aperture coefficient

For fixed $x\in A_W$, (3) gives $E(x,t)\sim A t^{-1/2}$ and $J O(x,t)/E(x,t)\sim -J x/(2Dt)$, where $A=(\Gamma\sqrt{4\pi D})^{-1}$, uniformly as $t\to\infty$ with $t\le \delta^{-1}$ and $\delta\to0$. Choose a small fixed $b>0$ so that $|J O|\ge\delta |E|$ at every aperture site for sufficiently large $t\le b\delta^{-1}$. Each minimum in (1) then equals $\delta^2 E^2$. This lower bound integrates to $(4\gamma m A^2+o(1))\delta^2\log L_\delta$; a fixed starting time and the factor $b$ change the logarithmic interval by bounded amounts. For the upper bound, integrate $\delta^2E^2$ up to $L_\delta$ and, if $T>L_\delta=\delta^{-1}$, integrate $J^2O^2$ on the remaining tail using (4), for an additional $O(\delta^2)$. The coefficient reduces to $4\gamma m A^2=2m/(\pi J^2)$.

For comparison, for the same fixed aperture when $T\to\infty$ and $\delta\to0$, the pooled coefficient has the finite limit

$$
\frac{h^2_{\rm site}}{\delta^2}\ \longrightarrow\
4\gamma\sum_{x\in A_W}
\frac{\bigl(\int_0^\infty E_0(x,t)O_0(x,t)\,dt\bigr)^2}
{\int_0^\infty O_0(x,t)^2\,dt},
$$

where the subscript $0$ denotes the $\delta=0$ kernels. The integrals follow by the uniform temporal bounds, while $\delta^2 I_E$ tends to zero. The adjacent sites supply a strictly positive numerator as proved above, so the limit is positive.
