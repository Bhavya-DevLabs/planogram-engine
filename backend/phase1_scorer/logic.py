from typing import List, Dict

from backend.phase1_scorer.utils import (
    robust_zscore,
    normalize_velocity,
)


def calculate_scores(
    velocities: List[float],
    margins: List[float],
    weights: Dict[str, float],
    anchors: Dict[str, float],
) -> List[float]:
    """
    Phase 1 scorer: pure function.
    Returns score Sᵢ per item index.
    """

    norm_velocity = normalize_velocity(
        velocities,
        anchors["velocity_p25"],
        anchors["velocity_p75"],
    )

    z_velocity = robust_zscore(
        norm_velocity,
        anchors["velocity_median"],
        anchors["velocity_iqr"],
    )

    z_margin = robust_zscore(
        margins,
        anchors["margin_median"],
        anchors["margin_iqr"],
    )

    scores: List[float] = []

    for i in range(len(velocities)):
        score = (
            weights["velocity"] * z_velocity[i]
            + weights["margin"] * z_margin[i]
        )
        scores.append(score)

    return scores
