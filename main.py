from ultralytics import YOLO

model = YOLO("yolov8n-seg.pt")
model.train(
data=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\data.yaml",
epochs=100,
hsv_h=0.015,       
hsv_s=0.4,        
hsv_v=0.4,
device=0,
)

model = YOLO(r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\runs\segment\train\weights\best.pt")
model.val(data=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\data.yaml", split='test',device=0)

model.predict(source=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\test\images", device=0)