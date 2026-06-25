# Pose Estimation Fitness Tracker — Square 1 AI starter

**Part of [Square 1 AI](https://square1-tutor.vercel.app) · Computer Vision · Project 6.**

✅ **Data included.** The dataset is committed in [`dataset/`](dataset/) and is the **same standardized dataset every learner uses** — so results are comparable. It is 100% synthetic and Square 1-owned (no third-party or personal data). You can also download it as a single file from the project page on Square 1.

🖼️ **Computer vision, no heavy downloads.** The core task runs on the included images with the libraries in `requirements.txt` — no model weights or internet needed. The named deep-learning tool is a **stretch goal** only.

MIT licensed — fork it, build on it, put it in your portfolio.

---

# Pose Estimation Fitness Tracker — starter

Starter for Square 1 AI **Computer Vision · Project 6**. Count squat reps from a stick-figure workout video using classical computer vision — detect coloured joints, measure the knee angle, debounce, count.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## The data
The dataset ships in `dataset/` — 200 ordered `images/frame_###.png` frames plus `labels.csv` (per-frame joints, `knee_angle`, `hip_angle`, `rep_state`). The data dictionary and full brief are on your Square 1 project page.

## Your task
Three tests define the contract — they fail until you implement the stubs in `posetracker/`:
```bash
pytest -q
python cli.py dataset/
```
Pipeline: `load_frame_and_joints` → `detect_joints` (segment each joint by its unique colour, take the blob centroid) → `knee_angle` (interior angle at hip–knee–ankle) → `rep_state` (`up`/`down` by threshold) → count `down`→`up` transitions **with hysteresis** so near-threshold wobble doesn't double-count. Then score: rep-count accuracy vs `labels.csv` and mean knee-angle error in degrees.

The contract tests use only `numpy` + `Pillow` on tiny in-test frames, so they run anywhere. `opencv-python` and `scikit-image` are in `requirements.txt` for your own implementation and the stretch goals. MIT licensed.
