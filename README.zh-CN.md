# 基于 YOLOv8n-cls 的 FER2013 表情识别

[English](README.md) | 中文

基于 [FER2013](https://www.kaggle.com/datasets/msambare/fer2013) 数据集、
使用 Ultralytics YOLOv8n-cls 进行人脸表情分类，附带一个数据集划分小工具和
ONNX 导出脚本。本仓库只保留分类相关代码。

## 结果

### 复现自训练日志

数字直接取自 `docs/results/` 下保留的 `results.csv` 文件，取 Top-1 精度
达到峰值的 epoch。

| 实验 | 训练轮数 | 最佳轮次 | Top-1 精度 |
|---|---|---|---|
| `light_aug_10ep` | 10 | 10 | **60.18%** |
| `light_aug_30ep` | 30 | 30 | **62.06%** |
| `light_aug_long_71ep` | 71（提前停止） | 61 | **64.40%** |

### 论文报告值（本地未保留日志）

以下数字来自配套论文。它们在本仓库中**没有**对应的 `results.csv`，因此
特意单独列出。

| 配置 | Top-1 精度 | 说明 |
|---|---|---|
| Baseline YOLOv8n-cls | 61.02% | 论文报告值 |
| Baseline + CBAM | 44.84% | 论文报告值，负结果 |
| Baseline + Transformer | 61.61% | 论文报告值 |
| 论文最终模型 | 64.30% | 论文报告值 |

论文最终数字（64.30%）对应本文记录的长轮次实验，其最佳精度为
epoch 61 的 64.40%。本 README 采用日志记录值。

## 方法

- **模型：** YOLOv8n 分类（`yolov8n-cls`），`imgsz=64`，`batch=32`
  （与 `docs/results/*/args.yaml` 记录一致）。
- **优化器：** `optimizer: auto`（Ultralytics 默认；解析为 AdamW，
  `lr0=0.01`、`lrf=0.01`、`momentum=0.937`、`weight_decay=0.0005`、
  `warmup_epochs=3`）——数值以 `docs/results/*/args.yaml` 记录为准。
- **增强（低强度）：** `hsv_h=0.005–0.015`、`hsv_s=0.15`、`hsv_v=0.15`、
  `degrees=2`、`translate=0.03`、`scale=0.15`、`fliplr=0.5`；每次实验的
  精确参数见 `docs/results/` 下对应的 `args.yaml`。
- **数据划分：** 原 FER2013 训练集的 40% 用于训练、10% 用于验证，
  官方测试集原样保留（`src/split_dataset.py`，seed 42）。

## 关键发现

精度提升来自**低强度增强与更长训练**（60.18% → 62.06% → 64.40%），
而更重的注意力改动并没有帮助：CBAM 变体精度反而下降（44.84%，作为负结果
如实报告），Transformer 变体仅与基线持平。

## 仓库结构

```
configs/
  data.yaml            # 数据集描述（7 类表情）
docs/
  results/             # 每次记录实验的原始 results.csv + args.yaml
src/
  split_dataset.py     # 从 FER2013/ 生成 FER2013_split/（train/val/test）
  train.py             # YOLOv8n-cls 训练入口
  export_onnx.py       # 将分类模型导出为 ONNX
```

## 安装

```bash
pip install -r requirements.txt
```

`yolov8n-cls.pt` 由 Ultralytics 在首次运行时自动下载。
数据集、权重、`runs/` 与 PDF 均通过 `.gitignore` 排除。

## 数据

下载 FER2013 并按 `FER2013/train/<class>/...` 与
`FER2013/test/<class>/...` 布局放置，然后生成训练所用划分：

```bash
python src/split_dataset.py
```

该脚本保留原训练集的 40% 用于训练、10% 用于验证；官方测试集原样复制。
比例、种子与路径均在文件顶部设置。

## 训练

```bash
python src/train.py
```

默认：`yolov8n-cls.pt`、`imgsz=64`、`batch=32`、10 个 epoch。数据集
目录相对 `src/train.py` 解析，与工作目录无关。`device` 与 `workers` 保持
Ultralytics 默认值——如需指定 GPU 或仅用 CPU，请显式传入。输出位于
`runs/classify/baseline_cls/`。

## 导出 ONNX

```bash
python src/export_onnx.py
```

## 局限

- **不含 Transformer 与 CBAM 变体。** 论文中的自定义模型 YAML 与注意力模块
  代码未随本项目保留。这些变体的报告数字（CBAM 44.84%、Transformer 61.61%）
  仅作为报告值列出——无法从本仓库复现，此处也没有重构任何实现。
- **已移除检测与 GUI 代码。** 原项目还包含人脸检测与桌面 GUI；两者超出分类
  实验范围，已删除。
- **小规模实验。** 所有记录实验最多 71 个 epoch、`imgsz=64`、使用缩减的
  训练划分，绝对精度低于完整 FER2013 基准。

## 许可证

MIT — 见 [LICENSE](LICENSE)。Copyright (c) 2026 usushio-n.
