import os
import random
import shutil
from pathlib import Path

# ===== 修改这里 =====
SOURCE_ROOT = r"FER2013"        # 原数据路径
TARGET_ROOT = r"FER2013_split"  # 输出路径

TRAIN_RATIO = 0.4
VAL_RATIO = 0.1
SEED = 42
# ===================

random.seed(SEED)

train_src = Path(SOURCE_ROOT) / "train"
test_src = Path(SOURCE_ROOT) / "test"

target_train = Path(TARGET_ROOT) / "train"
target_val = Path(TARGET_ROOT) / "val"
target_test = Path(TARGET_ROOT) / "test"

classes = [d.name for d in train_src.iterdir() if d.is_dir()]
classes.sort()

def create_dirs(base):
    for cls in classes:
        (base / cls).mkdir(parents=True, exist_ok=True)

create_dirs(target_train)
create_dirs(target_val)
create_dirs(target_test)

print("开始划分数据集...")

# ===== 从train里划分 train/val =====
for cls in classes:
    cls_path = train_src / cls
    images = list(cls_path.glob("*"))

    random.shuffle(images)

    total = len(images)
    n_train = int(total * TRAIN_RATIO)
    n_val = int(total * VAL_RATIO)

    train_imgs = images[:n_train]
    val_imgs = images[n_train:n_train + n_val]

    for img in train_imgs:
        shutil.copy2(img, target_train / cls / img.name)

    for img in val_imgs:
        shutil.copy2(img, target_val / cls / img.name)

    print(f"{cls}: train={len(train_imgs)}, val={len(val_imgs)}")

# ===== test直接复制 =====
for cls in classes:
    cls_path = test_src / cls
    images = list(cls_path.glob("*"))

    for img in images:
        shutil.copy2(img, target_test / cls / img.name)

print("\n数据集划分完成！")