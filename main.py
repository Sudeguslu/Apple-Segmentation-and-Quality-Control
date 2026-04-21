from ultralytics import YOLO

model = YOLO("yolov8n-seg.pt")
model.train(
data=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\data.yaml",
epochs=100,
copy_paste=0.3,
perspective=0.0003,
shear=0.1,
hsv_h=0.015,       
hsv_s=0.4,        
hsv_v=0.4,
fliplr=0.5,
mosaic=1.0,
degrees=10,
scale=0.3,
batch=16, 
workers=2,
device=0,
)

model = YOLO(r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\runs\segment\train2\weights\best.pt")
model.val(data=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\data.yaml", split='test',device=0)

model.predict(source=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\test\images", device=0)