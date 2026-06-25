"""
Frame + label I/O. Open a PNG frame as a numpy array and read its ground-truth
joints from labels.csv. Tests define the contract.
"""
from __future__ import annotations

# Each joint type is drawn in a unique colour (R, G, B). Use these to segment
# the markers in detect.py. (Same values documented in the data dictionary.)
JOINT_COLORS = {
    "head":       (255, 0, 0),
    "l_shoulder": (0, 255, 0),
    "r_shoulder": (0, 0, 255),
    "l_elbow":    (255, 255, 0),
    "r_elbow":    (255, 0, 255),
    "l_wrist":    (0, 255, 255),
    "r_wrist":    (255, 128, 0),
    "hip":        (128, 0, 255),
    "knee":       (0, 200, 120),
    "ankle":      (255, 255, 255),
}


def load_frame_and_joints(image_path: str, labels_csv: str, frame_index: int):
    """Load one frame + its ground-truth joints.

    TODO:
      - open `image_path` with Pillow and return it as an (H, W, 3) uint8 numpy array
      - read `labels_csv`, find the row whose frame_index == `frame_index`
      - parse its `joints` JSON column into {name: (x, y)} (floats)
    Return (frame_array, joints_dict).
    """
    raise NotImplementedError("Implement load_frame_and_joints")
