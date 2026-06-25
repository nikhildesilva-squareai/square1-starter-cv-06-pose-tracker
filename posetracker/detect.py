"""
Joint detection from pixels. Each joint marker is a small disc in a unique colour;
recover {joint: (x, y)} from the image alone (don't read the label column here).
Tests define the contract.
"""
from __future__ import annotations


def detect_joints(frame, joint_colors, tol: int = 40) -> dict:
    """Find each joint's pixel position by its colour.

    TODO for each (name, color) in `joint_colors`:
      - build a mask of pixels within `tol` of `color` (vectorised numpy, no per-pixel
        Python loops); the dim background noise is far from the saturated marker colours
      - take the centroid (mean x, mean y) of the matching pixels as the joint position
      - if nothing matches, fall back to the single closest pixel
    Return {name: (x, y)} with float coordinates.
    """
    raise NotImplementedError("Implement detect_joints")
