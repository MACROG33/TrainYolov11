#คำสั่ง เทรน
yolo task=detect mode=train model=yolo11n.pt data=config/dataset.yaml epochs=100 imgsz=640 device=0 batch=16 workers=0

#Predict
yolo task=detect mode=predict model=D:/Project/ProjectTrafficLightDetection/runs/detect/train2/weights/best.pt source=annotations_txt/val/images/000800_jpg.rf.0b5841cea550b5d5941cfd5171a672a9.jpg show=True

#สั่ง test
yolo task=detect mode=val model=D:/Project/ProjectTrafficLightDetection/runs/detect/train/weights/best.pt data=D:/Project/ProjectTrafficLightDetection/config/dataset.yaml split=test
