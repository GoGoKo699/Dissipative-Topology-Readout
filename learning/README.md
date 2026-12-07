# Learn the readout

Start with the [SSH source bridge](ASBOTH_BRIDGE.md) for bulk winding and notation. The [30-milestone map](MILESTONES.md) connects those foundations to the first-loss experiment and its resource bounds.

## An exactly solvable starting case

Imagine that one family of bonds is turned off. If $`(v,w)=(g,0)`$, a walker prepared at $`A_0`$ can move only to $`B_0`$. If $`(v,w)=(0,g)`$, it can move only to $`B_1`$. In both cases the walker has the same two-state evolution with coupling $`g>0`$ and loss rate $`\gamma`$ on the neighboring site.

A click has exactly the same time law in the two cases. Its site identifies which coupling is nonzero. A trial with no click is equally likely in both cases, so a fair guess on that outcome gives an error equal to half its probability. Every prepared walker enters that accounting. This example uses isolated dimers to make the role of the record visible.

## Approach the transition

Now keep both bonds active and nearly equal. The walker can reach many lossy sites, and a site label is only partial evidence for either winding. The claim compares the two dimerizations at fixed mean hopping $`J`$, fixed loss rate $`\gamma`$ and known bond difference magnitude $`\delta=|v-w|`$. At horizons above a fixed microscopic scale, the number of preparations at fixed confidence is of order

$$
\frac{1}{\delta^2\min(\sqrt T,\delta^{-1})}.
$$

The slow population lives near the momentum of destructive interference. A late time window and two reflected spatial bands select a small set of losses with a useful directional imbalance. Count the two directional bins and pool every other outcome, including a surviving walker. The [first-jump analysis](../science/first-jump.md) proves the limit on the full detector and the guarantee of this three-outcome detector.

| Question | Read |
| --- | --- |
| Where do the two windings and the common spectrum come from? | [Anchor bridge](ASBOTH_BRIDGE.md) |
| Which preparation, loss process and decision does the bound cover? | [Model](../science/model.md) |
| When do timestamps help, and how many time labels suffice? | [Finite aperture](../science/finite-aperture.md) |
| How can I check the formulas numerically? | [Verification](../verification/README.md) |
| How does this relate to quantized mean displacement? | [Related work](../references/RELATED_WORK.md) |
