# Dissipative Topology Readout

**How many quantum walks does it take to resolve a winding-number transition?**

Prepare a walker on the lossless sublattice of a Su–Schrieffer–Heeger chain. Let it evolve until its first loss, or stop at a fixed deadline. The two possible chains have the same pair of hopping strengths in opposite order, with bond difference $`\delta`$. The detector knows the unit-cell orientation. Each preparation counts, including runs with no click.

For fixed hopping and loss scales and a cutoff $`T`$ above a constant microscopic time, the optimal number of preparations at fixed error is

$$
N^\star(T,\delta)
= \Theta\left(\frac{1}{\delta^2\min(\sqrt{T},\delta^{-1})}\right).
$$

One late time window and a left-or-right report attain this order. At $`T`$ of order $`\delta^{-2}`$, the required number of walkers is of order $`\delta^{-1}`$. Releasing the apparatus on each click gives a total expected occupied time of order $`\delta^{-2}`$.

| Detector record | What it can resolve |
| --- | --- |
| Click time or no click | The two bond orders give identical laws. |
| Time and site of the click | The full-record bound above, with an explicit critical crossover. |
| One late time window and two mirrored spatial bins | The same preparation-count scaling with three possible reports. |
| Sites resolved only within a fixed window | Timestamps improve the attainable information by a logarithmic factor at long cutoffs. Geometrically spaced time bins recover that gain. |

The test uses a fixed localized input and a detector on the lossy sublattice. It distinguishes two calibrated hypotheses. The result concerns the observed loss record, with the remaining walker traced out at the cutoff.

## Read the science

| Topic | Source |
| --- | --- |
| Chain, hypotheses, detector and resource accounting | [Model](science/model.md) |
| Matched shot bounds and three-outcome test | [First-jump readout](science/first-jump.md) |
| Exact crossover and the resource cost of waiting | [Critical crossover and occupied time](science/critical-time.md) |
| Limited detector coverage and coarse timing | [Finite detector aperture](science/finite-aperture.md) |
| Winding readout, experimental context and closest comparisons | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

The [learning guide](learning/README.md) connects the SSH winding invariant to the loss experiment. The [30 milestones](learning/MILESTONES.md) give a route through the background, proof and detector design. The [reading map](llms.txt) points to the exact claims.

Install the [verification dependencies](verification/requirements.txt) and run the checks from the repository root.

~~~bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
~~~

The [verification guide](verification/README.md) explains what the finite calculations test and how they relate to the analytic results.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
