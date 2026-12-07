"""Check dissipative SSH first-jump laws by Fourier and time quadrature."""

from dataclasses import dataclass
from math import erf, exp, pi, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss


@dataclass(frozen=True)
class RecordComparison:
    full: float
    time_only: float
    gated_direction: float
    gated_slabs: float
    aperture_timed: float
    aperture_pooled: float
    aperture_bins: tuple[float, ...]
    dwell: float
    conservation_error: float
    reflection_error: float


def squared_hellinger(first, second):
    return np.sum((np.sqrt(first) - np.sqrt(second)) ** 2)


def evolution_kernel(t, root, slow):
    # The divided difference stays finite at the repeated root.
    exponential = np.exp(t * slow)
    quotient = np.full_like(root, t)
    np.divide(-np.expm1(-t * root), root, out=quotient, where=root != 0)
    return exponential * quotient


def time_quadrature(horizon, gate_end, timestamp_edges, order):
    first_edge = min(horizon, 0.125)
    panels = int(np.ceil(np.log(horizon / first_edge) / np.log(1.35)))
    panel_edges = np.geomspace(first_edge, horizon, panels + 1)
    panel_edges = np.unique(np.r_[0.0, panel_edges, gate_end / 2, gate_end, timestamp_edges])
    nodes, weights = leggauss(order)
    for left, right in zip(panel_edges[:-1], panel_edges[1:]):
        half_width = (right - left) / 2
        yield (left + right) / 2 + half_width * nodes, half_width * weights


def compare_records(
    delta, horizon, *, gamma=2.0, hopping=1.0, radius=1.0, cells=None,
    timestamp_edges=(), order=24,
):
    damping = gamma / 2
    diffusion = hopping**2 / damping
    if cells is None:
        cells = 2 ** int(np.ceil(np.log2(max(128.0, 32 * sqrt(diffusion * horizon)))))
    j = np.arange(cells)
    x = (j - 0.5 + cells / 2) % cells - cells / 2
    reflected = (1 - j) % cells
    timestamp_edges = np.asarray(timestamp_edges)
    k = 2 * pi * np.fft.fftfreq(cells)
    phase = np.exp(-1j * k)
    center = hopping * (1 + phase)
    tilt = (delta / 2) * (1 - phase)
    q = np.stack([center + tilt, center - tilt])
    coupling_square = np.abs(q[0]) ** 2
    root = np.sqrt(damping**2 - 4 * coupling_square + 0j)
    slow = -2 * coupling_square / (damping + root)

    gate_end = min(horizon, damping / (4 * delta**2))
    gate_length = sqrt(diffusion * gate_end)
    right = x > 0
    right_slab = (x >= 0.5 * gate_length) & (x <= 2.0 * gate_length)
    aperture = np.abs(x) <= radius
    inside_mass = np.zeros((2, np.count_nonzero(aperture)))
    bin_mass = np.zeros((max(0, len(timestamp_edges) - 1), *inside_mass.shape))
    direction_mass = np.zeros((2, 2))
    slab_mass = np.zeros((2, 2))
    loss_mass = np.zeros(2)
    full = time_only = timed = dwell = reflection_error = 0.0

    for times, weights in time_quadrature(horizon, gate_end, timestamp_edges, order):
        for t, weight in zip(times, weights):
            kernel = evolution_kernel(t, root, slow)
            amplitudes = np.fft.ifft(q * kernel, axis=1)
            density = gamma * np.abs(amplitudes) ** 2
            rate = density.sum(axis=1)
            loss_mass += weight * rate
            full += weight * squared_hellinger(*density)
            time_only += weight * squared_hellinger(*rate)
            inside_density = density[:, aperture]
            timed += weight * squared_hellinger(*inside_density)
            inside_mass += weight * inside_density
            bin_index = np.searchsorted(timestamp_edges, t) - 1
            if 0 <= bin_index < len(bin_mass):
                bin_mass[bin_index] += weight * inside_density
            reflection_error = max(
                reflection_error, np.max(np.abs(density[0] - density[1, reflected]))
            )
            if gate_end / 2 < t < gate_end:
                direction_mass[:, 0] += weight * density[:, right].sum(axis=1)
                direction_mass[:, 1] += weight * density[:, ~right].sum(axis=1)
                slab_mass[:, 0] += weight * density[:, right_slab].sum(axis=1)
                slab_mass[:, 1] += weight * density[:, right_slab[reflected]].sum(axis=1)

            a = np.exp(t * slow) - slow * kernel
            dwell += weight * np.mean(np.abs(a) ** 2 + coupling_square * np.abs(kernel) ** 2)

    kernel = evolution_kernel(horizon, root, slow)
    a = np.exp(horizon * slow) - slow * kernel
    survival = np.mean(np.abs(a) ** 2 + coupling_square * np.abs(kernel) ** 2)
    conservation_error = float(np.max(np.abs(loss_mass + survival - 1)))

    # Direction and slab records include a third outcome for everything else.
    direction = np.column_stack([direction_mass, 1 - direction_mass.sum(axis=1)])
    slabs = np.column_stack([slab_mass, 1 - slab_mass.sum(axis=1)])
    pooled = np.column_stack([inside_mass, 1 - inside_mass.sum(axis=1)])
    # Each partition assigns separate labels to a prefix of the time bins.
    # The remainder retains its site label and has a single time label.
    binned = []
    for distinct_bins in range(len(bin_mass) + 1):
        retained = bin_mass[:distinct_bins]
        remainder = inside_mass - retained.sum(axis=0)
        retained_h2 = squared_hellinger(retained[:, 0], retained[:, 1])
        binned.append(squared_hellinger(*remainder) + retained_h2)
    return RecordComparison(
        full=full, time_only=time_only,
        gated_direction=squared_hellinger(*direction), gated_slabs=squared_hellinger(*slabs),
        aperture_timed=timed, aperture_pooled=squared_hellinger(*pooled),
        aperture_bins=tuple(binned),
        dwell=dwell, conservation_error=conservation_error, reflection_error=reflection_error,
    )


def crossover_limit(scaled_time, gamma=2.0, hopping=1.0):
    """Limit of H²/δ for T = scaled_time/δ²."""
    radius = sqrt(4 * scaled_time / gamma)
    error_function = erf(radius)
    return (
        4 / (pi * hopping)
        + 2 * (error_function - error_function**2) / hopping
        - 2 * exp(-radius**2) * error_function / (hopping * sqrt(pi) * radius)
    )


def check_record(result):
    assert result.conservation_error < 2e-10, result
    assert result.reflection_error < 2e-12, result
    assert result.time_only < 1e-25, result
    assert result.full >= result.gated_direction > 0, result
    assert result.full >= result.gated_slabs >= 0, result
    assert result.full >= result.aperture_timed >= result.aperture_pooled > 0, result


def check_short_time():
    delta = 0.12
    gamma = 2.0
    horizon = 0.002
    result = compare_records(delta, horizon, gamma=gamma)
    check_record(result)
    prediction = (2 * gamma / 3) * delta**2 * horizon**3
    np.testing.assert_allclose(result.full, prediction, rtol=0.005, atol=0)
    print(f"Short cutoff    H² / (2γδ²T³/3) = {result.full / prediction:.5f}")


def check_crossover():
    for scaled_time in (0.125, 1.0):
        expected = crossover_limit(scaled_time)
        previous_error = float("inf")
        for delta in (0.04, 0.02, 0.01):
            horizon = scaled_time / delta**2
            result = compare_records(delta, horizon)
            check_record(result)
            coefficient = result.full / delta
            relative_error = abs(coefficient / expected - 1)
            assert relative_error < previous_error, (delta, scaled_time, result)
            assert result.gated_direction / result.full > 0.04, result
            assert result.gated_slabs / result.full > 0.025, result
            previous_error = relative_error
            print(
                f"Crossover δ={delta:g}, δ²T={scaled_time:g}"
                f"    H²/δ={coefficient:.5f}, limit={expected:.5f}"
                f"    gated direction/full={result.gated_direction / result.full:.3f}"
            )
        assert previous_error < 0.06, (scaled_time, previous_error)


def check_aperture():
    # Radius one resolves the two nearest sites, x = +/- 1/2.
    gaps = (0.01, 0.0025, 0.000625)
    timed = []
    pooled = []
    for delta in gaps:
        timestamp_edges = tuple(4 * 2.0 ** np.arange(8)) if delta == gaps[-1] else ()
        result = compare_records(delta, 1 / delta, timestamp_edges=timestamp_edges)
        check_record(result)
        timed.append(result.aperture_timed / delta**2)
        pooled.append(result.aperture_pooled / delta**2)
        print(
            f"Two sites δ={delta:g}    timed H²/δ²={timed[-1]:.5f}"
            f"    pooled H²/δ²={pooled[-1]:.5f}"
        )
    predicted_slope = 4 / pi
    slope = (timed[-1] - timed[-2]) / np.log(gaps[-2] / gaps[-1])
    np.testing.assert_allclose(slope, predicted_slope, rtol=0.12, atol=0)
    assert pooled[-1] / pooled[-2] < 1.1
    assert timed[-1] > 2 * pooled[-1]
    h2_labels = np.array(result.aperture_bins) / gaps[-1]**2
    np.testing.assert_allclose(h2_labels[0], pooled[-1], rtol=1e-10)
    assert np.all(np.diff(h2_labels) > 0), h2_labels
    assert 0.60 * timed[-1] < h2_labels[-1] < timed[-1], h2_labels
    for labels in (1, 2, 4, 8):
        print(f"Two sites, K={labels}    H²/δ²={h2_labels[labels - 1]:.5f}")


def check_grid_and_dwell():
    delta = 0.025
    horizon = 8 / delta**2
    coarse = compare_records(delta, horizon, cells=4096)
    fine = compare_records(delta, horizon, cells=8192, order=36)
    check_record(coarse)
    check_record(fine)
    expected_dwell = 1 + 1 / (4 * delta)
    np.testing.assert_allclose(fine.dwell, expected_dwell, rtol=2e-7, atol=0)
    np.testing.assert_allclose(
        [coarse.full, coarse.gated_direction],
        [fine.full, fine.gated_direction], rtol=0.003, atol=0,
    )
    np.testing.assert_allclose(coarse.aperture_timed, fine.aperture_timed, rtol=0.01)
    print(f"Grid and dwell    occupied time={fine.dwell:.6f}, limit={expected_dwell:.6f}")


def main():
    repeated = evolution_kernel(2.0, np.array([0.0 + 0j]), np.array([-0.5 + 0j]))
    np.testing.assert_allclose(repeated, [2 / exp(1)])
    check_short_time()
    check_crossover()
    check_aperture()
    check_grid_and_dwell()
    print("All first-jump checks passed.")


if __name__ == "__main__":
    main()
