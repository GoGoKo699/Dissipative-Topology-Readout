# Reproduce the numerical checks

From the repository root, install NumPy and run the finite quadrature checks.

~~~bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
~~~

The script uses a periodic momentum grid to approximate the infinite line. At each time it evaluates the two-level propagator and transforms the lossy-sublattice amplitudes back to real space. Quadrature panels get wider at late times. The run includes a finer-grid comparison that also raises the time quadrature order.

| Check | Comparison |
|---|---|
| Jump record | Swapped bonds reflect the site distribution and preserve the click-time distribution. Integrated click mass plus survival gives unit probability. |
| Short cutoff | The full squared Hellinger distance approaches $2\gamma\delta^2T^3/3$. |
| Diffusive crossover | The computed $H^2/\delta$ approaches the closed-form scaling function at two fixed values of $\delta^2T$. A single gate and a direction outcome retain a positive fraction in the tested cases. |
| Finite aperture | With the two nearest loss sites resolved, the timed $H^2/\delta^2$ grows at the predicted logarithmic rate as $\delta$ decreases. Pooling the times yields a bounded coefficient over this sweep. Refining the timestamps into dyadic intervals increases distinguishability. |
| Occupied time | The long-cutoff mean approaches the infinite-cutoff value $2/\gamma+\gamma/(8J\delta)$. |

Here $\delta=|v-w|$, $J=(v+w)/2$ and $\gamma$ is the loss rate on the lossy sublattice. The Hellinger convention is $H^2=\int(\sqrt{dP}-\sqrt{dQ})^2$. At the smallest gap in the two-site sweep, the script finds $H^2/\delta^2\approx9.45$ with exact times, $6.29$ with eight time labels, and $1.15$ with sites alone. Reports of a loss outside the symmetric aperture and the no-click outcome have equal probabilities under the two hypotheses. The numerical checks sample finite grids and cutoffs. The analytical bounds are in the [first-jump proof](../science/first-jump.md) and the [finite-aperture proof](../science/finite-aperture.md).
