"""Train a YOLOv8n classification model on the FER2013 split.

Usage (from the repository root):
    python src/train.py

The dataset directory is resolved relative to this file, so the current
working directory does not matter.
"""

from pathlib import Path

from ultralytics import YOLO

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "FER2013_split"

if __name__ == "__main__":
    model = YOLO("yolov8n-cls.pt")
    model.train(
        data=str(DATA_DIR),
        epochs=10,
        imgsz=64,
        batch=32,  # matches the thesis runs (args.yaml)
        project=str(REPO_ROOT / "runs" / "classify"),
        name="baseline_cls",
        # device/workers: ultralytics defaults, pass explicitly if needed
    )
