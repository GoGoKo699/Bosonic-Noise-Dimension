"""Check the Gaussian-marginal correlated pair and its finite-energy rate."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from mpmath import iv


def check_angular_moments() -> dict:
    # Uniform angular quadrature is exact for each nonzero integer frequency here.
    # The radial second moment equals one for both the graph and the comparator.
    theta = 2 * np.pi * np.arange(32) / 32
    first = np.exp(1j * theta)
    second = np.exp(2j * theta)
    real_coordinates = np.column_stack(
        (first.real, first.imag, second.real, second.imag)
    )
    covariance = real_coordinates.T @ real_coordinates / len(theta)
    covariance_residual = np.max(np.abs(covariance - np.eye(4) / 2))
    if covariance_residual > 1e-14:
        raise ArithmeticError("the correlated and independent covariances differ")

    # With R^2 standard exponential, E[R^3] is Gamma(5/2).
    radial_third_moment = math.gamma(2.5)
    coupled_moment = radial_third_moment * np.mean(first**2 * second.conj())
    independent_moment = radial_third_moment * np.mean(
        first[:, None] ** 2 * second[None, :].conj()
    )
    if abs(coupled_moment - radial_third_moment) > 1e-14:
        raise ArithmeticError("the harmonic correlation was not retained")
    if abs(independent_moment) > 1e-14:
        raise ArithmeticError("the independent angular moment should vanish")
    return {
        "maximum_covariance_residual": float(covariance_residual),
        "correlated_third_moment": float(coupled_moment.real),
        "independent_third_moment_magnitude": float(abs(independent_moment)),
    }


def check_finite_rate() -> dict:
    """Enclose the evaluated analytic lower bounds with directed intervals."""
    iv.dps = 40
    energy = iv.mpf(100)
    delta_squared = iv.mpf(17) / (200 * (energy + 1))
    center_variance = (1 + iv.sqrt(delta_squared / 2)) ** 2 + delta_squared / 6
    grid_entropy = iv.log(iv.pi * iv.e * center_variance / delta_squared, 2)

    def thermal_entropy(photons):
        return (photons + 1) * iv.log(photons + 1, 2) - photons * iv.log(photons, 2)

    cases = [
        ("no_jitter", iv.mpf(0), "0.80"),
        ("positive_jitter", iv.mpf(1) / 10_000, "0.67"),
    ]
    report = {"photons_per_oscillator": int(energy.a), "cases": {}}
    for name, jitter_variance, threshold in cases:
        residual_power = (1 - jitter_variance) * 5 * delta_squared / 2 + 2 * jitter_variance
        exchange_photons_per_mode = (2 * energy + 1) * residual_power / 4
        analytic_bound = (
            2 * thermal_entropy(energy)
            - grid_entropy
            - 4 * thermal_entropy(exchange_photons_per_mode)
        )
        if not analytic_bound.a > iv.mpf(threshold):
            raise ArithmeticError(f"{name} failed the stated interval lower bound")
        report["cases"][name] = {
            "jitter_variance": str(jitter_variance),
            "analytic_lower_bound_interval_qubits_per_block": str(analytic_bound),
            "certified_strict_lower_bound_qubits_per_block": threshold,
        }
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the JSON result to this path")
    output = parser.parse_args().output
    text = json.dumps(
        {"angular_moments": check_angular_moments(), "finite_rate": check_finite_rate()},
        indent=2,
    )
    print(text)
    if output is not None:
        output.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
