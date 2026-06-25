"""
End-to-end rep counter:  python cli.py dataset/

Walks the frames in order, detects joints by colour, computes the knee angle,
counts reps with hysteresis, and scores against labels.csv:
  - rep-count accuracy  (your count vs the labelled count)
  - mean knee-angle error in degrees (your angle vs the label column)
"""
from __future__ import annotations

import csv
import os
import sys

from posetracker import (
    JOINT_COLORS,
    load_frame_and_joints,
    detect_joints,
    knee_angle,
    rep_state,
    count_reps,
)


def main(dataset_dir: str) -> None:
    labels_csv = os.path.join(dataset_dir, "labels.csv")
    img_dir = os.path.join(dataset_dir, "images")

    with open(labels_csv, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    det_angles, abs_errs = [], []
    for r in rows:
        i = int(r["frame_index"])
        frame, _gt_joints = load_frame_and_joints(
            os.path.join(img_dir, f"frame_{i:03d}.png"), labels_csv, i
        )
        joints = detect_joints(frame, JOINT_COLORS)
        ang = knee_angle(joints["hip"], joints["knee"], joints["ankle"])
        det_angles.append(ang)
        abs_errs.append(abs(ang - float(r["knee_angle"])))

    # Labelled rep count (down->up transitions in the label column).
    label_reps, prev = 0, None
    for r in rows:
        s = r["rep_state"]
        if prev == "down" and s == "up":
            label_reps += 1
        prev = s

    my_reps = count_reps(det_angles)
    mean_err = sum(abs_errs) / len(abs_errs)

    print(f"Frames: {len(rows)}")
    print(f"Reps — yours: {my_reps}   labelled: {label_reps}   "
          f"{'MATCH' if my_reps == label_reps else 'MISMATCH'}")
    print(f"Mean knee-angle error vs labels: {mean_err:.2f} deg")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dataset/")
