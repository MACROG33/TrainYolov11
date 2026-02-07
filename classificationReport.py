import os
from sklearn.metrics import classification_report
import pandas as pd

# ------- ตั้งค่า Path -------
gt_folder = r"dataset_split/test/labels"  # โฟลเดอร์เฉลย (Ground Truth)
pred_folder = r"runs\detect/val/"  # โฟลเดอร์ที่ YOLO ทายไว้ (หลังรัน mode=val)

class_names = [
    "dont_go_straight_arrow",
    "dont_turn_left",
    "dont_turn_right",
    "go_straight_arrow",
    "green_light_circle",
    "off_light",
    "red_light_circle",
    "sign_number",
    "turn_left",
    "turn_right",
    "yellow_light",
]

y_true = []
y_pred = []

# อ่านไฟล์จากโฟลเดอร์เฉลยเป็นหลัก
for filename in os.listdir(gt_folder):
    if not filename.endswith(".txt"):
        continue

    gt_path = os.path.join(gt_folder, filename)
    pred_path = os.path.join(pred_folder, filename)

    # ดึง Class ID จากเฉลย
    with open(gt_path, "r") as f:
        gt_classes = [int(line.split()[0]) for line in f.readlines()]
        y_true.extend(gt_classes)

    # ดึง Class ID จากที่ Model ทาย (ถ้าไฟล์ไม่มี แปลว่า Model มองไม่เห็น ให้ใส่ค่า -1 หรือคลาสหลอก)
    if os.path.exists(pred_path):
        with open(pred_path, "r") as f:
            pred_classes = [int(line.split()[0]) for line in f.readlines()]
            # กรณีจำนวนวัตถุในรูปไม่เท่ากัน อาจต้องใช้ Logic จับคู่ (IoU)
            # แต่แบบง่ายคือการเติมให้ครบ list หรือเทียบค่าเฉลี่ยภาพ
            y_pred.extend(pred_classes[: len(gt_classes)])
            if len(pred_classes) < len(gt_classes):
                y_pred.extend([-1] * (len(gt_classes) - len(pred_classes)))
    else:
        y_pred.extend([-1] * len(gt_classes))  # -1 แทนการตรวจจับพลาด (Background)

# แสดงผลรายงาน
report = classification_report(
    y_true, y_pred, target_names=class_names, labels=range(len(class_names))
)
print("YOLO Classification Report:\n")
print(report)
