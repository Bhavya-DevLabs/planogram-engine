from typing import Iterable, List
import numpy as np


def robust_zscore(
    values: Iterable[float],
    median: float,
    iqr: float,
) -> List[float]:
    if iqr == 0:
        return [0.0 for _ in values]
    return [(v - median) / iqr for v in values]


def normalize_velocity(
    velocities: Iterable[float],
    p25: float,
    p75: float,
) -> List[float]:
    denom = p75 - p25
    if denom == 0:
        return [0.0 for _ in velocities]
    return [(v - p25) / denom for v in velocities]


def clip_values(
    values: Iterable[float],
    min_value: float,
    max_value: float,
) -> List[float]:
    return list(np.clip(values, min_value, max_value))
