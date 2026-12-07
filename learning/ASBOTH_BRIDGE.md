# From the SSH chain to loss readout

The educational anchor is János K. Asbóth, László Oroszlány and András Pályi, *A Short Course on Topological Insulators: Band-structure topology and edge states in one and two dimensions*, arXiv:1509.02295v1, 8 September 2015. Read Chapter 1 in the open version. The later book appeared in *Lecture Notes in Physics*, volume 919, in 2016. [Version record](https://arxiv.org/abs/1509.02295v1) · [Open chapter text](https://arxiv.org/html/1509.02295v1) · [Book record](https://doi.org/10.1007/978-3-319-25607-8)

| Chapter 1 reading | Role in this project |
| --- | --- |
| [1.1 The SSH Hamiltonian](https://arxiv.org/pdf/1509.02295v1#page=9) | Read a single-particle lattice as two sites per cell joined by alternating couplings. |
| [1.2 Bulk Hamiltonian](https://arxiv.org/pdf/1509.02295v1#page=11) | Transform translations to momentum phases. Use the off-diagonal Bloch matrix and its bands. |
| [1.4 Chiral symmetry](https://arxiv.org/pdf/1509.02295v1#page=17) | Interpret the planar Bloch loop and compute its winding. |
| [1.5 Number of edge states as a topological invariant](https://arxiv.org/pdf/1509.02295v1#page=22) | Interpret the gap closing that separates the two dimerizations in a fixed cell convention. |

The [milestone map](MILESTONES.md) follows these foundations with the open-system and statistical arguments.

## SSH basis and Bloch convention

The source uses $`|m,A\rangle,|m,B\rangle`$ for the two single-particle states in each cell. Our $`|A_j\rangle,|B_j\rangle`$ have the same roles. A hop of strength $`v`$ joins sites in the same cell. We orient the lattice so the hop of strength $`w`$ from $`A_j`$ ends at $`B_{j+1}`$.

Write the real-space amplitudes as Fourier integrals with the inverse factor $`e^{ikj}`$. In the $`(A,B)`$ basis, the closed Bloch Hamiltonian is

```math
H(k)=\begin{pmatrix}
0&\overline{q(k)}\\
q(k)&0
\end{pmatrix},
\qquad q(k)=v+w e^{-ik}.
```

With this orientation, the off-diagonal element quoted in the source is transposed relative to the matching expression here. Reflecting the cell axis conjugates the Bloch loop. Its enclosure of the origin and the bulk gap are unchanged.

## Chiral winding and the gap

The operator with eigenvalues $`+1`$ on $`A`$ and $`-1`$ on $`B`$ anticommutes with the closed hopping Hamiltonian. The Bloch loop lies in a plane, and the winding can be read from whether the origin lies inside the circle. Choosing the counterclockwise orientation for $`\overline{q(k)}`$ gives winding $`0`$ for $`v>w`$ and $`1`$ for $`w>v`$. One can pass between the two by closing the gap at $`k=\pi`$, where the two hoppings cancel when $`v=w`$.

The scientific model fixes a unit-cell labeling, the position of the excitation and the mapping of detector labels to left and right. It uses the pair

$$
(v,w)=(J+\delta/2,J-\delta/2)
\quad\text{or}\quad
(v,w)=(J-\delta/2,J+\delta/2),
\qquad 0\lt \delta\ll J.
$$

Both choices give $`|q(k)|^2=v^2+w^2+2vw\cos k`$ and have closed-chain half-gap $`\delta`$. The band energies alone leave the two alternatives indistinguishable. [Model](../science/model.md)

## From a bulk Hamiltonian to a record

The initial state is a single excitation at $`A_0`$. Its environment removes population from a $`B`$ site at rate $`\gamma`$. The unnormalized state of a run still waiting for a click evolves with

$$
H_{\mathrm{eff}}(k)=H(k)-i(\gamma/2)|B\rangle\langle B|.
$$

The environment's records are resolved by site. For the amplitude $`b_j(t)`$ on $`B_j`$, the density for a first click at that site is $`\gamma|b_j(t)|^2`$. The surviving squared norm at the cutoff $`T`$ is the probability of the no-click outcome. Thus the measured law is normalized over both click records and the surviving runs.

Rudner and Levitov introduced the site-resolved lossy walk and derived the quantized all-time mean displacement. Rakovszky, Asbóth and Alberti analyzed dwell times and showed finite-time effects on displacement. The project uses this monitored dynamics to ask for the statistical separation of two finite-time records and the resources needed to attain it. [Related work](../references/RELATED_WORK.md) · [First-jump analysis](../science/first-jump.md)

## From a record to a resource law

In each momentum mode the lossy amplitude is $`-i q(k)`$ times a time-dependent function of $`|q(k)|^2`$. Summing its squared magnitude over sites by Parseval removes the phase of $`q(k)`$. Keeping the site allows phase differences between momentum modes to survive. Near $`k=\pi`$, the two terms of the amplitude have even and odd spatial profiles. Their cross term reverses sign on swapping the bonds and on reflecting the detector.

The local statistical tool compares two likelihoods $`P,Q`$ through the squared Hellinger distance $`H^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2`$. The affinity $`\rho=1-H^2/2`$ multiplies across independent draws. A small Hellinger distance therefore sets a cost of order $`1/H^2`$ preparations at fixed confidence. The full-record proof bounds this distance by integrating the slow-mode contribution. Its matching detector counts rare losses in reflected spatial bands during a late time window. If a detector resolves a bounded window near the origin, how it pairs position with time changes the attainable rate. [First-jump analysis](../science/first-jump.md) · [Finite detector aperture](../science/finite-aperture.md)
