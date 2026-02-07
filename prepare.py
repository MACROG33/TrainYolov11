import os
import random
import shutil

# เริ่มต้นการตั้งค่าพาธ
source_images = r"dataset\images"
source_labels = r"dataset\labels"
dest_folder = "dataset_split"

# กำหนดสัดส่วนการแบ่งข้อมูล 80/10/10
train_ratio = 0.8
val_ratio = 0.1
test_ratio = 0.1
# -----------------------

# สร้างโฟลเดอร์ปลายทาง
for split in ["train", "val", "test"]:
    os.makedirs(os.path.join(dest_folder, split, "images"), exist_ok=True)
    os.makedirs(os.path.join(dest_folder, split, "labels"), exist_ok=True)

# ดึงรายชื่อไฟล์รูปภาพ
files = [f for f in os.listdir(source_images) if f.endswith((".jpg", ".png", ".jpeg"))]
random.seed(42)  # ล็อคค่า random ไว้เพื่อให้รันกี่ครั้งก็ได้การแบ่งเหมือนเดิม
random.shuffle(files)

# คำนวณจุดตัด
num_files = len(files)
train_end = int(num_files * train_ratio)
val_end = train_end + int(num_files * val_ratio)

train_files = files[:train_end]
val_files = files[train_end:val_end]
test_files = files[val_end:]


def move_files(file_list, split_type):
    print(f"กำลังคัดลอก {split_type} set จำนวน {len(file_list)} ไฟล์...")
    for f in file_list:
        # คัดลอกรูป
        shutil.copy(
            os.path.join(source_images, f),
            os.path.join(dest_folder, split_type, "images", f),
        )

        # คัดลอก label (ชื่อไฟล์ต้องตรงกัน)
        label_f = os.path.splitext(f)[0] + ".txt"
        src_label = os.path.join(source_labels, label_f)
        if os.path.exists(src_label):
            shutil.copy(
                src_label, os.path.join(dest_folder, split_type, "labels", label_f)
            )


# รันการย้ายไฟล์
move_files(train_files, "train")
move_files(val_files, "val")
move_files(test_files, "test")

print("\n--- แบ่งข้อมูลเรียบร้อยแล้ว! ---")
print(f"Train: {len(train_files)} | Val: {len(val_files)} | Test: {len(test_files)}")
