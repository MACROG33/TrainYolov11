import os
from collections import Counter

# ------- ตั้งค่า -------
label_folder = r"dataset_split\\val\\labels"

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
# ----------------------

class_counter = Counter()

# ดึงรายชื่อไฟล์ .txt ทั้งหมดออกมาทำลิสต์ไว้ก่อน
label_files = [f for f in os.listdir(label_folder) if f.endswith(".txt")]
total_files = len(label_files)

print(f"กำลังเริ่มประมวลผลไฟล์ทั้งหมด {total_files} ไฟล์...\n")

for idx, filename in enumerate(label_files, 1):
    file_path = os.path.join(label_folder, filename)

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            try:
                class_id = int(line.split()[0])
                class_counter[class_id] += 1
            except (IndexError, ValueError):
                continue

# พิมพ์ขึ้นบรรทัดใหม่หลังจบ Loop
print("\n\n" + "=" * 40)
print("สรุปจำนวน Class ทั้งหมด (Class count summary):")
print("=" * 40)

for class_id in range(len(class_names)):
    count = class_counter.get(class_id, 0)
    name = class_names[class_id]
    print(f"ID {class_id:2d} | {name:<25} : {count:,} objects")

print("=" * 40)
print(f"ประมวลผลเสร็จสิ้น! รวมวัตถุทั้งหมด: {sum(class_counter.values()):,} จุด")
