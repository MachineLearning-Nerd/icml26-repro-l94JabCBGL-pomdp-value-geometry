"""Exact finite POMDP instances transcribed from arXiv:2606.03048."""

from __future__ import annotations

import numpy as np


def geometry_223() -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Appendix E.1 / Figures 2--3: 2 states, 2 actions, 3 observations."""
    transitions = np.array(
        [
            [[0.85, 0.15], [0.25, 0.75]],
            [[0.65, 0.35], [0.15, 0.85]],
        ],
        dtype=float,
    )
    rewards = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=float)
    beta = np.array([[0.80, 0.10, 0.10], [0.30, 0.65, 0.05]], dtype=float)
    return transitions, rewards, beta, 0.9


def figure4_222() -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Appendix E.2 instance used for initial-distribution dependence."""
    transitions = np.array(
        [
            [[0.85, 0.15], [0.25, 0.75]],
            [[0.65, 0.35], [0.15, 0.85]],
        ],
        dtype=float,
    )
    rewards = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=float)
    beta = np.array([[0.65, 0.35], [0.35, 0.65]], dtype=float)
    return transitions, rewards, beta, 0.9


def figure5_222(partially_observable: bool) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    """Appendix E.4 instance, in its full- and partial-observation variants."""
    transitions = np.array(
        [
            [[0.8, 0.2], [0.3, 0.7]],
            [[0.4, 0.6], [0.9, 0.1]],
        ],
        dtype=float,
    )
    rewards = np.array([[1.0, 0.2], [0.5, 1.5]], dtype=float)
    beta = (
        np.array([[0.7, 0.3], [0.2, 0.8]], dtype=float)
        if partially_observable
        else np.eye(2, dtype=float)
    )
    return transitions, rewards, beta, 0.9

