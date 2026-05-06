from ultralytics import YOLO
from pathlib import Path

model = YOLO(r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\runs\segment\train\weights\best.pt")

new_images_path = r"C:\Users\Sude\Desktop\DeepThink_Staj\yeni_görseller" 

results = model.predict(
    source=new_images_path,
    save=True,
    project=r"C:\Users\Sude\Desktop\DeepThink_Staj\elma-tespiti.v3i.yolo8\tahmin_sonuclari",
    show_labels=False,
    show_conf=False,
    show_boxes=False,
    classes=[0]
)