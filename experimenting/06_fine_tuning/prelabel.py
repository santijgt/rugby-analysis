import cv2
import json
from pathlib import Path
from rfdetr import RFDETRNano, RFDETRLarge

FRAMES_FOLDER = Path("data/frames/rugby3")
OUTPUT_DIR = Path("data/labels")
OUTPUT_FILE = Path(OUTPUT_DIR / "rugby3_tasks_large.json")
DONE_FILE = OUTPUT_DIR / "rugby3_2026-12-18_json.json"
PERSON_THRESHOLD = 0.5
BALL_THRESHOLD = 0.3
PERSON_ID = 1
BALL_ID = 37
MODEL_CLASS = RFDETRLarge
model = MODEL_CLASS()
predictor = model.inference()
tasks = []

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

done = set()
with open(DONE_FILE) as f:
    for task in json.load(f):
        done.add(task["data"]["image"].split("/")[-1])

for image_path in sorted(FRAMES_FOLDER.glob("*.jpg")):
    if image_path.name in done:
        continue
    number = int(image_path.stem.split("_")[1])
    if (number // 150) % 2 == 0:
        continue
    frame = cv2.imread(str(image_path))
    img_h, img_w = frame.shape[:2]

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    detections = predictor.predict(rgb, threshold=BALL_THRESHOLD)

    results = []
    for box, class_id, conf in zip(detections.xyxy, detections.class_id, detections.confidence):
        if class_id == PERSON_ID and conf > PERSON_THRESHOLD:
            label = "player"
        elif class_id == BALL_ID and conf > BALL_THRESHOLD:
            label = "ball"
        else:
            continue

        x1, y1, x2, y2 = box

        result = {
            "from_name": "label",
            "to_name": "image",
            "type": "rectanglelabels",
            "original_width": img_w,
            "original_height": img_h,
            "value": {
                "x": float(100 * x1 / img_w),
                "y": float(100 * y1 / img_h),
                "width": float(100 * (x2 - x1) / img_w),
                "height": float(100 * (y2 - y1) / img_h),
                "rectanglelabels": [label],
                },
            }

        results.append(result)

    tasks.append({
        "data": {"image": f"/data/local-files/?d=rugby3/{image_path.name}"},
        "predictions": [{"model_version": "rfdetr-large-coco", "result": results}],
    })

with open(OUTPUT_FILE, "w") as f:
    json.dump(tasks, f, indent=2)
print(f"Wrote {len(tasks)} tasks to {OUTPUT_FILE}")