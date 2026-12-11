# FER2013 Expression Recognition with YOLOv8n-cls

English | [中文](README.zh-CN.md)

Facial expression classification on [FER2013](https://www.kaggle.com/datasets/msambare/fer2013)
using Ultralytics YOLOv8n-cls, plus a small dataset-splitting utility and an
ONNX export script. This repository keeps the classification code only.

## Results

### Reproduced from training logs

Read directly from the `results.csv` files kept under `docs/results/`, at the
epoch where Top-1 accuracy peaked.

| Run | Epochs trained | Best epoch | Top-1 acc |
|---|---|---|---|
| `light_aug_10ep` | 10 | 10 | **60.18%** |
| `light_aug_30ep` | 30 | 30 | **62.06%** |
| `light_aug_long_71ep` | 71 (early-stopped) | 61 | **64.40%** |

### Thesis-reported (no local logs kept)

From the accompanying thesis. These are **not** backed by a `results.csv` in
this repository and are listed separately on purpose.

| Configuration | Top-1 acc | Note |
|---|---|---|
| Baseline YOLOv8n-cls | 61.02% | thesis-reported |
| Baseline + CBAM | 44.84% | thesis-reported, negative result |
| Baseline + Transformer | 61.61% | thesis-reported |
| Thesis final model | 64.30% | thesis-reported |

The thesis final figure (64.30%) corresponds to the long run logged here, which
peaked at 64.40% on epoch 61. This README reports the logged value.

## Method

- **Model:** YOLOv8n classification (`yolov8n-cls`), `imgsz=64`, `batch=32`
  (as recorded in `docs/results/*/args.yaml`).
- **Optimizer:** `optimizer: auto` (Ultralytics default; resolves to AdamW with
  `lr0=0.01`, `lrf=0.01`, `momentum=0.937`, `weight_decay=0.0005`,
  `warmup_epochs=3`) — values as recorded in `docs/results/*/args.yaml`.
- **Augmentation (light):** `hsv_h=0.005–0.015`, `hsv_s=0.15`, `hsv_v=0.15`,
  `degrees=2`, `translate=0.03`, `scale=0.15`, `fliplr=0.5`; the exact values
  for each run are in its `args.yaml` under `docs/results/`.
- **Data split:** 40% of the original FER2013 train split for training, 10% for
  validation, official test split unchanged (`src/split_dataset.py`, seed 42).

## Key finding

The accuracy gain came from **light augmentation and longer training** (60.18%
→ 62.06% → 64.40%), while the heavier attention modifications did not help:
the CBAM variant degraded accuracy (44.84%, a negative result reported
honestly), and the Transformer variant only matched the baseline level.

## Repository layout

```
configs/
  data.yaml            # dataset description (7 expression classes)
docs/
  results/             # raw results.csv + args.yaml for each logged run
src/
  split_dataset.py     # builds FER2013_split/ (train/val/test) from FER2013/
  train.py             # YOLOv8n-cls training entry point
  export_onnx.py       # exports the classification model to ONNX
```

## Setup

```bash
pip install -r requirements.txt
```

`yolov8n-cls.pt` is downloaded automatically by Ultralytics on first run.
Datasets, weights, `runs/` and PDFs are excluded via `.gitignore`.

## Data

Download FER2013 and lay it out as `FER2013/train/<class>/...` and
`FER2013/test/<class>/...`, then generate the split used for training:

```bash
python src/split_dataset.py
```

The script keeps 40% of the original FER2013 train split for training and 10%
for validation; the official test split is copied unchanged. Ratios, seed and
paths are set at the top of the file.

## Training

```bash
python src/train.py
```

Defaults: `yolov8n-cls.pt`, `imgsz=64`, `batch=32`, 10 epochs. The dataset
directory is resolved relative to `src/train.py`, so the working directory does
not matter. `device` and `workers` are left at Ultralytics defaults — pass them
explicitly for a specific GPU or a CPU-only run. Outputs go to
`runs/classify/baseline_cls/`.

## Export to ONNX

```bash
python src/export_onnx.py
```

## Limitations

- **Transformer and CBAM variants are not included.** The custom model YAML and
  the attention-module code from the thesis were not preserved in this project.
  The reported numbers for those variants (CBAM 44.84%, Transformer 61.61%) are
  listed as reported figures only — they cannot be reproduced from this
  repository, and no implementation has been reconstructed here.
- **Detection and GUI code removed.** The original project also contained face
  detection and a desktop GUI; both were outside the scope of the classification
  experiments and were deleted.
- **Small-scale runs.** All logged runs use at most 71 epochs at `imgsz=64` on a
  reduced training split, so absolute accuracy is well below full-FER2013
  benchmarks.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 usushio-n.
