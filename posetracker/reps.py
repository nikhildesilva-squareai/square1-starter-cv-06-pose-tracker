"""
Angle + rep logic. Turn three joint positions into the knee angle, threshold to
up/down, and count reps over a sequence with hysteresis. Tests define the contract.
"""
from __future__ import annotations


def knee_angle(hip, knee, ankle) -> float:
    """Interior angle (degrees) at the knee, formed by hip-knee-ankle.

    TODO: vectors knee->hip and knee->ankle; angle = arccos(dot / (|a||b|)),
    converted to degrees. Large ~ standing straight, small ~ deep squat.
    """
    raise NotImplementedError("Implement knee_angle")


def rep_state(angle: float, threshold: float = 120.0) -> str:
    """Classify a single frame: 'down' if angle < threshold else 'up'."""
    raise NotImplementedError("Implement rep_state")


def count_reps(angles, threshold: float = 120.0, hysteresis: float = 6.0) -> int:
    """Count squat reps over a sequence of per-frame knee angles.

    A rep is a 'down'->'up' transition. Use HYSTERESIS so a noisy angle hovering
    near the threshold doesn't flip back and forth and over-count:
      - flip to 'down' only when angle < threshold - hysteresis
      - flip back to 'up' only when angle > threshold + hysteresis
    Return the number of completed reps.
    """
    raise NotImplementedError("Implement count_reps")
