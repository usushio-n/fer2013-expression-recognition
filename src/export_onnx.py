from ultralytics import YOLO

# 加载官方分类模型
model = YOLO("yolov8n-cls.pt")

# 导出 ONNX
onnx_path = model.export(format="onnx")

print("导出完成：", onnx_path)