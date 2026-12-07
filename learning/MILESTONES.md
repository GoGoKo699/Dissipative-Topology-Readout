# Project understanding map

The **30 milestones** follow a walker from the closed SSH chain to a statistical decision from its first loss. The first **12** build the chain, the detection record and the comparison between records. The remaining **18** connect the slow modes to matching shot bounds and then examine which parts of the record a detector needs to retain.

The [Asbóth, Oroszlány and Pályi bridge](ASBOTH_BRIDGE.md) connects the opening milestones to the single educational anchor. The [model](../science/model.md) specifies the experiment, the [first-jump analysis](../science/first-jump.md) gives the full-record bounds, and the [aperture analysis](../science/finite-aperture.md) treats spatially restricted detection.

| Milestones | Route |
| --- | --- |
| [M01](#m01-one-walker-on-two-sublattices)–[M05](#m05-a-physical-orientation) | From one hop to bulk winding |
| [M06](#m06-the-monitored-loss)–[M12](#m12-the-complete-binary-experiment) | From monitored loss to a hypothesis test |
| [M13](#m13-the-two-mode-generator)–[M19](#m19-the-duration-of-informative-trials) | Exact amplitudes and an upper bound on full-record information |
| [M20](#m20-the-diffusive-profile)–[M25](#m25-preparations-and-occupied-time) | The matching detector and the resource law |
| [M26](#m26-a-detector-with-finite-aperture)–[M30](#m30-the-complete-readout-story) | Detector access, evidence and interpretation |

## Background and preliminaries

### M01 One walker on two sublattices

**Central question.** What can move during a run?

**Understanding target.** Use the basis states $`|A_j\rangle,|B_j\rangle`$ for a single excitation on an infinite chain. A unit cell contains one of each. The walker starts at $`|A_0\rangle`$.

**Prerequisites.** None within this map.

**Conceptual connection.** The cell index locates the walker, while the sublattice determines whether loss can occur at that position.

**Canonical sources.** [Anchor bridge, SSH basis](ASBOTH_BRIDGE.md#ssh-basis-and-bloch-convention) and [model](../science/model.md).

### M02 The alternating bonds

**Central question.** Where can the walker go directly from $`A_0`$?

**Understanding target.** Locate the two direct transitions $`A_0\leftrightarrow B_0`$ and $`A_0\leftrightarrow B_1`$ with amplitudes $`v`$ and $`w`$. Track the swap at fixed mean $`J=(v+w)/2`$ and fixed magnitude $`\delta=|v-w|`$.

**Prerequisites.** [M01](#m01-one-walker-on-two-sublattices).

**Conceptual connection.** Exchanging the strong and weak bonds changes the physical direction of stronger initial loss from the prepared site.

**Canonical sources.** [Anchor bridge, SSH basis](ASBOTH_BRIDGE.md#ssh-basis-and-bloch-convention) and [model](../science/model.md).

### M03 Momentum and interference

**Central question.** Why do two real hopping amplitudes combine into a complex number?

**Understanding target.** Transform the cell index to momentum $`k`$. Explain the factor of $`e^{-ik}`$ from a one-cell hop and derive the $`A`$-to-$`B`$ matrix element $`q(k)=v+w e^{-ik}`$.

**Prerequisites.** [M02](#m02-the-alternating-bonds).

**Conceptual connection.** At $`k=\pi`$ the two paths interfere destructively. Their residual coupling is the signed bond difference.

**Canonical sources.** [Anchor bridge, SSH basis](ASBOTH_BRIDGE.md#ssh-basis-and-bloch-convention) and [first-jump analysis](../science/first-jump.md).

### M04 Gap and winding

**Central question.** How can equal energy bands describe different winding?

**Understanding target.** Sketch the circle traced by $`q(k)`$, with radius $`w`$ and center $`v`$. Compare its enclosure of the origin with the energy bands $`\pm|q(k)|`$, which remain fixed under a swap of $`v,w`$.

**Prerequisites.** [M03](#m03-momentum-and-interference).

**Conceptual connection.** The complex phase supplies the winding. Both hypotheses have the same positive half-gap $`\delta`$ in the closed chain.

**Canonical sources.** [Anchor bridge, winding](ASBOTH_BRIDGE.md#chiral-winding-and-the-gap) and [model](../science/model.md).

### M05 A physical orientation

**Central question.** What makes the two winding labels operational in the same experiment?

**Understanding target.** Fix the unit-cell convention, the starting site and the mapping of detector labels to directions. Reflect $`B_j`$ about $`j=1/2`$ to implement the exchange of the two bonds in the first-loss record.

**Prerequisites.** [M02](#m02-the-alternating-bonds), [M04](#m04-gap-and-winding).

**Conceptual connection.** A calibrated origin and orientation let a left-right imbalance identify a signed dimerization. A relabeling changes that interpretation.

**Canonical sources.** [Anchor bridge, winding](ASBOTH_BRIDGE.md#chiral-winding-and-the-gap) and [model](../science/model.md).

### M06 The monitored loss

**Central question.** What happens when a detector registers a loss?

**Understanding target.** Treat a jump at site $`B_j`$ as removal of the only excitation at rate $`\gamma`$ times the unnormalized occupation at that site. Separate amplitude damping $`\Gamma=\gamma/2`$ from the probability loss rate.

**Prerequisites.** [M01](#m01-one-walker-on-two-sublattices).

**Conceptual connection.** The empty chain is absorbing. One trial yields at most one site and time pair.

**Canonical sources.** [Anchor bridge, loss](ASBOTH_BRIDGE.md#from-a-bulk-hamiltonian-to-a-record) and [model](../science/model.md).

### M07 Survival and censorship

**Central question.** How do trials with no registered loss enter the experiment?

**Understanding target.** Use the squared norm of the unnormalized no-click state as the survival probability. Integrate the sum of the site densities through the cutoff $`T`$ and account for its complement as a separate outcome.

**Prerequisites.** [M06](#m06-the-monitored-loss).

**Conceptual connection.** Each preparation contributes an outcome and consumes its trial resources, including preparations that survive the cutoff.

**Canonical sources.** [Model](../science/model.md) and [first-jump analysis](../science/first-jump.md).

### M08 Complete and coarsened records

**Central question.** Which transfers of information take place after the loss?

**Understanding target.** Tell apart a complete site and time pair, a timestamp alone, a site alone and the output of a time-gated direction counter. Describe all four as classical records from the same preparation and monitored evolution.

**Prerequisites.** [M07](#m07-survival-and-censorship).

**Conceptual connection.** Distinguish suppressing part of the report from changing how the walker is monitored. The statistical comparison uses the former operation.

**Canonical sources.** [Model](../science/model.md) and [aperture analysis](../science/finite-aperture.md).

### M09 Statistical overlap

**Central question.** Which distance sets the scale of the number of walkers?

**Understanding target.** Interpret the squared Hellinger distance as the integral of the squared difference between square-root likelihoods. Use the convention $`H^2=2(1-\rho)`$, where $`\rho`$ is the affinity. Include the no-click atom in the measure.

**Prerequisites.** [M07](#m07-survival-and-censorship).

**Conceptual connection.** When a bin is rare, its probability difference and the scale of its probability both matter to distinguishability.

**Canonical sources.** [Anchor bridge, test](ASBOTH_BRIDGE.md#from-a-record-to-a-resource-law) and [first-jump analysis](../science/first-jump.md).

### M10 Independent repetitions

**Central question.** How does a small per-trial separation build into a decision?

**Understanding target.** Multiply affinities of independent records to obtain $`\rho^n`$ for $`n`$ preparations. Relate that product to the error of the optimal binary likelihood test with equal priors.

**Prerequisites.** [M09](#m09-statistical-overlap).

**Conceptual connection.** A per-trial distance of order $`a`$ sets a preparation cost of order $`1/a`$ at fixed confidence when $`a`$ is small.

**Canonical sources.** [Anchor bridge, test](ASBOTH_BRIDGE.md#from-a-record-to-a-resource-law) and [first-jump analysis](../science/first-jump.md).

### M11 The rare-bin estimate

**Central question.** How much can a single informative bin contribute?

**Understanding target.** For two bin probabilities $`p,q`$, factor their difference to get
$`(\sqrt p-\sqrt q)^2=(p-q)^2/(\sqrt p+\sqrt q)^2`$
when $`p+q>0`$. Bound the denominator between $`p+q`$ and $`2(p+q)`$.

**Prerequisites.** [M08](#m08-complete-and-coarsened-records), [M09](#m09-statistical-overlap).

**Conceptual connection.** A sparse detector can retain significant evidence if the retained bins carry a sufficiently large relative imbalance.

**Canonical sources.** [First-jump analysis](../science/first-jump.md) and [aperture analysis](../science/finite-aperture.md).

### M12 The complete binary experiment

**Central question.** What are the inputs, the promise and the output?

**Understanding target.** State the two calibrated SSH dimerizations with mean $`J`$ and separation $`\delta`$, the prepared site, the known loss rate and the cutoff. Specify the recorded first-jump outcome and the decision between the two winding sectors.

**Prerequisites.** [M05](#m05-a-physical-orientation), [M08](#m08-complete-and-coarsened-records), [M10](#m10-independent-repetitions), [M11](#m11-the-rare-bin-estimate).

**Conceptual connection.** The model fixes the number of preparations, occupied duration and retained record as distinct experimental quantities.

**Canonical sources.** [Model](../science/model.md) and [anchor bridge](ASBOTH_BRIDGE.md).

## Narrative and innovation

### M13 The two-mode generator

**Central question.** How does monitored loss change the Bloch dynamics?

**Understanding target.** Derive the two-dimensional generator on $`a(k,t),b(k,t)`$ by adding $`-\Gamma`$ on the lossy diagonal. Eliminate $`a`$ to obtain the damped scalar equation for $`b`$ with initial derivative $`-i q(k)`$.

**Prerequisites.** [M03](#m03-momentum-and-interference), [M06](#m06-the-monitored-loss).

**Conceptual connection.** The phase of $`q`$ appears in the initial derivative, and $`|q|^2`$ determines the two decay roots.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M14 A common propagator

**Central question.** Which part of the exact lossy amplitude changes under the bond swap?

**Understanding target.** Write the lossy amplitude as $`-iq(k)g(t,|q(k)|^2)`$. Use the divided difference of the two exponential solutions, with the continuous limit at coincident roots.

**Prerequisites.** [M13](#m13-the-two-mode-generator).

**Conceptual connection.** The same time-dependent function multiplies both winding sectors. This isolates a spatial interference difference before any asymptotic expansion.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M15 Exact timing blindness

**Central question.** Can perfect timestamps distinguish the pair after the site is discarded?

**Understanding target.** Apply Parseval to sum the occupations over all loss sites. The sum depends on $`k`$ through $`|q|^2`$ and is identical under the swap. The no-click probabilities then agree as well.

**Prerequisites.** [M07](#m07-survival-and-censorship), [M14](#m14-a-common-propagator).

**Conceptual connection.** A clock contributes information through its association with space. The marginal clock record is exactly blind to the bond sign.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M16 Even and odd spatial profiles

**Central question.** Where does sign information reappear in position space?

**Understanding target.** Shift momentum to $`k=\pi+u`$ and center the loss sites at $`x=j-\tfrac12`$. Identify the signed even amplitude proportional to $`\delta`$ and the odd amplitude with strength set by $`J`$.

**Prerequisites.** [M05](#m05-a-physical-orientation), [M14](#m14-a-common-propagator).

**Conceptual connection.** The site likelihood contains a cross term whose sign reverses with the dimerization and also with reflection about the center.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M17 The pointwise information identity

**Central question.** Which envelope limits discrimination at a single site and time?

**Understanding target.** For real $`a,b`$, prove $`(|a+b|-|a-b|)^2=4\min(a^2,b^2)`$. Identify $`a,b`$ with the two parity components of the loss amplitude.

**Prerequisites.** [M09](#m09-statistical-overlap), [M16](#m16-even-and-odd-spatial-profiles).

**Conceptual connection.** At a site and time where either component is small, a strong remaining component yields a small square-root likelihood difference.

**Canonical sources.** [First-jump analysis](../science/first-jump.md) and [aperture analysis](../science/finite-aperture.md).

### M18 The slow root

**Central question.** Why do late losses come from near $`k=\pi`$?

**Understanding target.** Expand the smaller-magnitude decay root using $`\lambda_{\mathrm{slow}}=-|q|^2/\Gamma+O(|q|^4)`$ and $`|q|^2\simeq\delta^2+J^2u^2`$. Locate the diffusive momentum window and the mass timescale.

**Prerequisites.** [M13](#m13-the-two-mode-generator), [M16](#m16-even-and-odd-spatial-profiles).

**Conceptual connection.** Loss converts the quadratic dispersion of the slow decay rate into widths $`|u|\sim t^{-1/2}`$ and $`|x|\sim\sqrt t`$.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M19 The duration of informative trials

**Central question.** How large can the information be even with the complete record?

**Understanding target.** Apply the estimate from the even-amplitude square in M17, integrate momentum by Parseval and bound the late-time contribution by $`\delta^2\int (1+t)^{-1/2} e^{-c\delta^2t}dt`$ through the cutoff. In the microscopic regime use the initial linear growth of the loss amplitude.

**Prerequisites.** [M15](#m15-exact-timing-blindness), [M17](#m17-the-pointwise-information-identity), [M18](#m18-the-slow-root).

**Conceptual connection.** The estimate controls every detector obtained by coarsening the given site and time record.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M20 The diffusive profile

**Central question.** How can the momentum expansion predict the shape of a spatially resolved click?

**Understanding target.** Fourier transform the slow Gaussian in momentum. The even component is proportional to the heat kernel and the odd component to its spatial derivative, sharing the same exponential gap factor.

**Prerequisites.** [M16](#m16-even-and-odd-spatial-profiles), [M18](#m18-the-slow-root).

**Conceptual connection.** On a band with $`|x|/\sqrt t`$ bounded away from zero, the kernel and its derivative carry a predictable cross term with a definite sign.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M21 A three-outcome detector

**Central question.** How much of the full record has to reach the statistician?

**Understanding target.** Gate losses in a last time window whose duration is comparable to $`S=\min(T,c/\delta^2)`$. Count losses in two opposing diffusive spatial bands and send all other outcomes to a third bin. Locate the reflected bins and identify their interchanged likelihoods.

**Prerequisites.** [M08](#m08-complete-and-coarsened-records), [M20](#m20-the-diffusive-profile).

**Conceptual connection.** A time gate and a direction report expose the sign of the cross term, while pooling all other trials keeps the resource accounting intact.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M22 A lower bound from rare losses

**Central question.** Why do the late bins match the complete-record bound?

**Understanding target.** At cutoff scale $`S`$, use the heat kernel estimates to obtain a bin mass of order $`S^{-1/2}`$ and signed separation of order $`\delta`$. Insert these two scales into the rare-bin estimate from M11.

**Prerequisites.** [M11](#m11-the-rare-bin-estimate), [M20](#m20-the-diffusive-profile), [M21](#m21-a-three-outcome-detector).

**Conceptual connection.** The growing relative contrast offsets the declining number of late events and yields information of order $`\delta^2\sqrt S`$.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M23 The cutoff crossover

**Central question.** How do the short, diffusive and saturated regimes fit together?

**Understanding target.** Combine the upper and lower bounds and interpret the horizon factor $`\min(\sqrt T,\delta^{-1})`$ for horizons above a fixed microscopic scale. At very short times use the adjacent loss sites and the integrated cubic time dependence.

**Prerequisites.** [M19](#m19-the-duration-of-informative-trials), [M22](#m22-a-lower-bound-from-rare-losses).

**Conceptual connection.** With $`J,\gamma`$ fixed, saturation occurs for $`T`$ on the order of $`\delta^{-2}`$. This marks the scale on which the gap damps the slowly decaying near-dark modes.

**Canonical sources.** [Critical crossover and occupied time](../science/critical-time.md).

### M24 Shot cost at fixed confidence

**Central question.** What decision strategy and preparation count follow from the distance bounds?

**Understanding target.** Aggregate the likelihood ratios for independent records. For the three-bin strategy, compare the counts in the reflected bins. Invert the distance via affinity tensorization to translate each horizon regime into a preparation count.

**Prerequisites.** [M10](#m10-independent-repetitions), [M21](#m21-a-three-outcome-detector), [M23](#m23-the-cutoff-crossover).

**Conceptual connection.** Counting every preparation yields a fixed-confidence cost even when only a small fraction of trials populate the two directional bins.

**Canonical sources.** [First-jump analysis](../science/first-jump.md).

### M25 Preparations and occupied time

**Central question.** How can longer records improve shot cost without improving total occupied time?

**Understanding target.** Express the mean time of one trial with immediate reuse at loss as the survival integral through $`T`$. Compare its square-root growth and saturation scale with the reciprocal preparation law above microscopic cutoffs.

**Prerequisites.** [M07](#m07-survival-and-censorship), [M23](#m23-the-cutoff-crossover), [M24](#m24-shot-cost-at-fixed-confidence).

**Conceptual connection.** Near-dark modes supply the informative late losses and occupy the device while they persist. The accounting depends on the convention that a click frees the device for reuse. For adaptive deadlines, compare the increase in transcript Hellinger distance with the next trial’s expected duration.

**Canonical sources.** [Critical crossover and occupied time](../science/critical-time.md) and [related work](../references/RELATED_WORK.md).

### M26 A detector with finite aperture

**Central question.** What happens when resolved loss sites are confined to a symmetric interval?

**Understanding target.** Keep the site and time for $`|x|\le W`$. Consider an outside click as a spatially pooled report or, by symmetry, as part of the uninformative remainder. Compare the aperture radius with the diffusive width.

**Prerequisites.** [M08](#m08-complete-and-coarsened-records), [M15](#m15-exact-timing-blindness), [M20](#m20-the-diffusive-profile).

**Conceptual connection.** Late detection far from the origin can support the full-record bound. The aperture proof focuses on what remains visible near the origin.

**Canonical sources.** [Aperture analysis](../science/finite-aperture.md).

### M27 The smaller envelope inside the aperture

**Central question.** Which amplitude controls the information at late time close to the origin?

**Understanding target.** Compare even amplitude of size $`\delta t^{-1/2}`$ with odd amplitude of size $`|x|t^{-3/2}`$. Relate their balance to $`t`$ of order $`|x|/\delta`$ and the onset of the near-center approximation to $`t`$ of order $`W^2`$.

**Prerequisites.** [M17](#m17-the-pointwise-information-identity), [M20](#m20-the-diffusive-profile), [M26](#m26-a-detector-with-finite-aperture).

**Conceptual connection.** An intervening period can have an information density proportional to $`1/t`$, giving a logarithmic enhancement when timestamps are retained.

**Canonical sources.** [Aperture analysis](../science/finite-aperture.md).

### M28 Forgetting timestamps within the aperture

**Central question.** How many time labels capture the timestamp gain?

**Understanding target.** Compare integrating each site's squared Hellinger contribution with computing the distance after each site's likelihood is integrated. Follow the role of the early click mass in the pooled bin denominator, then compare it with bins that grow geometrically in time.

**Prerequisites.** [M11](#m11-the-rare-bin-estimate), [M26](#m26-a-detector-with-finite-aperture), [M27](#m27-the-smaller-envelope-inside-the-aperture).

**Conceptual connection.** A geometric sequence of gates retains a unit of information at each useful time scale. The gain grows with the number of time labels until it reaches the full logarithmic gain. A clock alone has identical statistics under the two signs.

**Canonical sources.** [Aperture analysis](../science/finite-aperture.md).

### M29 What the checks establish

**Central question.** Which observations ground the interpretation of the analytical results?

**Understanding target.** Trace the closed-band winding to the educational source, the all-time quantized mean and dwell estimate to prior work, and the statistical bounds to the project's proofs. Read the numerical tests as finite checks of the likelihood, coarsening and scaling estimates.

**Prerequisites.** [M23](#m23-the-cutoff-crossover), [M25](#m25-preparations-and-occupied-time), [M28](#m28-forgetting-timestamps-within-the-aperture).

**Conceptual connection.** Unbounded-time mean displacement and finite-record discrimination answer different questions about the same model. Finite calculations probe the analytic mechanism and code conventions.

**Canonical sources.** [Related work](../references/RELATED_WORK.md), [verification](../verification/README.md) and [anchor bridge](ASBOTH_BRIDGE.md).

### M30 The complete readout story

**Central question.** What resources actually reveal winding in this experiment?

**Understanding target.** Integrate the calibrated binary promise, identical survival laws, reflected loss patterns, near-dark diffusion, optimal preparation exponent and matching coarse detector. Explain how a finite aperture changes the usefulness of the clock and how a finite number of time labels recovers the gain.

**Prerequisites.** [M12](#m12-the-complete-binary-experiment), [M24](#m24-shot-cost-at-fixed-confidence), [M25](#m25-preparations-and-occupied-time), [M28](#m28-forgetting-timestamps-within-the-aperture), [M29](#m29-what-the-checks-establish).

**Conceptual connection.** To compare detector designs, specify the prepared state and physical record, then state the cutoff, spatial access, bit of direction information, preparation count and occupied time separately.

**Canonical sources.** [Model](../science/model.md), [first-jump analysis](../science/first-jump.md) and [aperture analysis](../science/finite-aperture.md).
