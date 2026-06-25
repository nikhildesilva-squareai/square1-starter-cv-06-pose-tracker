"""Contract tests — fail against the starter stubs; make them pass.

Tiny in-test frames only (numpy + Pillow + stdlib). Never read the big dataset.
"""
import csv
import json

import numpy as np
from PIL import Image

from posetracker import (
    load_frame_and_joints,
    detect_joints,
    knee_angle,
    rep_state,
)


def _tiny_frame_and_csv(tmp_path):
    """A 20x20 frame with three coloured markers + a one-row labels.csv."""
    colors = {
        "hip":   (128, 0, 255),
        "knee":  (0, 200, 120),
        "ankle": (255, 255, 255),
    }
    positions = {"hip": (5, 4), "knee": (5, 10), "ankle": (5, 16)}  # (x, y)
    arr = np.zeros((20, 20, 3), dtype=np.uint8)
    arr[:, :] = (18, 18, 24)
    for name, (x, y) in positions.items():
        arr[y, x] = colors[name]
    img_path = tmp_path / "frame_000.png"
    Image.fromarray(arr, "RGB").save(img_path)

    # Write with the csv module so the JSON's quotes are escaped exactly like the
    # real labels.csv (which is written by csv.DictWriter).
    csv_path = tmp_path / "labels.csv"
    joints_json = json.dumps({k: [float(x), float(y)] for k, (x, y) in positions.items()})
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["frame_index", "joints", "knee_angle", "hip_angle", "rep_state"])
        w.writerow([0, joints_json, 178.0, 170.0, "up"])
    return str(img_path), str(csv_path), colors, positions


def test_load_frame_and_joints(tmp_path):
    img_path, csv_path, _colors, positions = _tiny_frame_and_csv(tmp_path)
    frame, joints = load_frame_and_joints(img_path, csv_path, 0)
    assert isinstance(frame, np.ndarray) and frame.shape == (20, 20, 3)
    assert set(joints) == set(positions)
    hx, hy = joints["hip"]
    assert (round(hx), round(hy)) == positions["hip"]


def test_detect_joints_finds_markers(tmp_path):
    img_path, _csv_path, colors, positions = _tiny_frame_and_csv(tmp_path)
    frame = np.asarray(Image.open(img_path).convert("RGB"))
    found = detect_joints(frame, colors)
    assert set(found) == set(colors)
    for name, (x, y) in positions.items():
        fx, fy = found[name]
        assert abs(fx - x) <= 1 and abs(fy - y) <= 1  # centroid within a pixel


def test_knee_angle_and_rep_state():
    # Straight leg (hip, knee, ankle collinear) => ~180 deg => "up".
    straight = knee_angle((0.0, 0.0), (0.0, 10.0), (0.0, 20.0))
    assert abs(straight - 180.0) <= 1.0
    assert rep_state(straight) == "up"
    # A 90-degree bend at the knee => "down".
    bent = knee_angle((0.0, 0.0), (0.0, 10.0), (10.0, 10.0))
    assert abs(bent - 90.0) <= 1.0
    assert rep_state(bent) == "down"
