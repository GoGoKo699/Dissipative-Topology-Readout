# Fourier bounds for the aperture

The [finite-aperture result](finite-aperture.md) uses the uniform estimates on this page. The kernels, hypotheses and conventions agree with the [first-jump record](first-jump.md).

## Exact even and odd kernels

Use the Fourier convention $q_h(k)=v+w e^{-ik}$, where $h=\pm1$ labels $v=J+h\delta/2$, $w=J-h\delta/2$. Put $k=\pi+u$ and

$$
r=\delta^2\cos^2(u/2)+4J^2\sin^2(u/2).
$$

For each $r$, define $g(t,r)$ by $\partial_t^2g+\Gamma\partial_tg+rg=0$, $g(0,r)=0$, and $\partial_tg(0,r)=1$. At $x=j-1/2$, set

```math
\begin{aligned}
E(x,t)&=\int_{-\pi}^{\pi}\frac{du}{2\pi} e^{iux}\cos(u/2)g(t,r),\\
O(x,t)&=\int_{-\pi}^{\pi}\frac{du}{2\pi} e^{iux} 2i\sin(u/2)g(t,r).
\end{aligned}
```

Both kernels are real. $E$ is even in $x$, and $O$ is odd. The B amplitude equals $-i(-1)^j[h\delta E(x,t)+J O(x,t)]$. Consequently the two hypotheses exchange the probabilities of mirror sites at every time. The resolved-site records contribute all the Hellinger distance, and

```math
h^2_{\rm time}=4\gamma\int_0^T
\sum_{x\in A_W}\min(\delta^2E(x,t)^2,J^2 O(x,t)^2) dt .
```

Equation (1).

For a time bin $B$ at a single site, let $I_E=\int_B E^2dt$, $I_O=\int_B O^2dt$, and $I_C=\int_B EO dt$. The two probabilities have sum $2\gamma(\delta^2 I_E+J^2 I_O)$ and difference $4\gamma\delta J I_C$. Thus the bin's Hellinger contribution is comparable, up to fixed positive constants, to

```math
\delta^2 \frac{I_C^2}{\delta^2 I_E+J^2 I_O}.
```

Equation (2).

Zero-mass terms contribute zero. Formula (2) retains the sign of $EO$ until after time integration. That order matters for the site-only lower bound.

## Bounds on the Fourier integrals

Write $D=J^2/\Gamma$ and $K_t(x)=(4\pi Dt)^{-1/2}e^{-x^2/(4Dt)}$. For $t\ge1$ and $\delta^2t$ bounded, the local estimates are

```math
\begin{aligned}
E(x,t)&=\Gamma^{-1}e^{-\delta^2t/\Gamma}K_t(x)+O(t^{-3/2}),\\
O(x,t)&=\Gamma^{-1}e^{-\delta^2t/\Gamma}\partial_x K_t(x)
       +O(|x|t^{-5/2})
\end{aligned}
```

The estimates in (3) hold uniformly for $|x|/\sqrt{t}$ bounded. The absolute-error factor $|x|$ in the second line gives relative accuracy even at a fixed site close to the aperture center. In addition, for each nonnegative integer $N$, some constants $C_N,c>0$ give, when $t\ge1$,

```math
\begin{aligned}
|E(x,t)|&\le C_Nt^{-1/2}(1+|x|/\sqrt t)^{-N}e^{-c\delta^2t},\\
|O(x,t)|&\le C_Nt^{-1}(1+|x|/\sqrt t)^{-N}e^{-c\delta^2t},\\
|O(x,t)|&\le C_0|x|t^{-3/2}e^{-c\delta^2t}.
\end{aligned}
```

Equation (4).

On $0\le t\le1$, both kernels are bounded by $C_N(1+|x|)^{-N}$.

To prove these facts, write $g$ as the divided difference of $e^{t\lambda}$ at the roots $\lambda_\pm=(-\Gamma\pm\sqrt{\Gamma^2-4r})/2$, including the continuous value when the roots coincide. In a fixed neighborhood of $u=0$, choose $\delta$ and the neighborhood small enough for separated roots. Then $r=\delta^2+J^2u^2+O(\delta^2u^2+u^4)$ and the slow root is $-r/\Gamma+O(r^2)$. The slow-root prefactor is $\Gamma^{-1}+O(r)$, and the fast root gives an exponentially small term. In this neighborhood replacing $g$ by $\Gamma^{-1}e^{-(\delta^2+J^2u^2)t/\Gamma}$ has an error bounded by

$$
C\bigl[(\delta^2+u^2)+t(\delta^2+u^2)^2\bigr]
e^{-c(\delta^2+u^2)t}+Ce^{-ct}.
$$

Outside the neighborhood the two roots lie uniformly in the open left half-plane. There the divided difference is $O(t e^{-c t})$, including at a double root. Its fixed-order $u$ derivatives are polynomially bounded times a strictly decaying exponential. One can differentiate the $2\times2$ first-order system for $g,\partial_tg$ using iterated Duhamel integrals and its uniform exponentially bounded propagator. Gaussian integration proves the first line of (3). In the odd integral use $|\sin(ux)|\le |ux|$, replacing $2\sin(u/2)$ by $u$ with error $O(|u|^3)$. This proves the second line and the last bound in (4).

For the other bounds in (4), a derivative of the slow exponential costs at most a factor $C\sqrt t$ in the Gaussian integrals after reducing the Gaussian exponent by a fixed constant. The first derivative of its exponent in $u$ is $O(t|u|)$, and subsequent derivatives of the root are bounded. The sine multiplier gives a factor $t^{-1/2}$, or loses this factor when a derivative falls on it and saves one derivative of the exponential. Hence the $L^1$ norms of the derivatives of order $N$ of the even and odd symbols are bounded respectively by $C_N t^{(N-1)/2}e^{-c\delta^2 t}$ and $C_N t^{(N-2)/2}e^{-c\delta^2 t}$. Integration by parts gives (4). The two symbols and their derivatives are antiperiodic in $u$; the boundary terms vanish since $x$ is half-integer. For $t\le1$, the same integrations use uniform derivative bounds on the matrix exponential over a compact time interval.

Use the estimates above in the [aperture proofs](finite-aperture.md#pooling-the-times).
