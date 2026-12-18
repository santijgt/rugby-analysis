import json
import shutil
from pathlib import Path

FRAMES_FOLDER = Path("data/frames/rugby3")
OUTPUT_DIR = Path("data/datasets/rugby3_v1")
EXPORT_DIR = Path("data/labels")
EXPORT_FILE = EXPORT_DIR / "rugby3_2026-12-18b_json.json"
CATEGORIES = {"player": 1, "ball": 2, "referee": 3}
VALID_FRACTION = 0.2

with open(EXPORT_FILE) as f:
    all_tasks = json.load(f)

def build_split(split_tasks, split_dir):
    images = []
    annotations = []
    image_id = 0
    box_id = 0

    split_dir.mkdir(parents=True, exist_ok=True)

    for task in split_tasks:
        boxes = task["annotations"][-1]["result"]
        file_name = task["data"]["image"].split("/")[-1]
        shutil.copy(FRAMES_FOLDER / file_name, split_dir / file_name)

        image_id += 1
        images.append({"id": image_id, "file_name": file_name, "width": 1280, "height": 720})

        for box in boxes:
            v = box["value"]
            x = v["x"] * 1280 / 100
            y = v["y"] * 720 / 100
            w = v["width"] * 1280 / 100
            h = v["height"] * 720 / 100

            box_id += 1
            annotations.append({
                "id": box_id,
                "image_id": image_id,
                "category_id": CATEGORIES[v["rectanglelabels"][0]],
                "bbox": [x, y, w, h],
                "area": w * h,
                "iscrowd": 0,
            })

    coco = {
        "images": images,
        "annotations": annotations,
        "categories": [{"id": cid, "name": name} for name, cid in CATEGORIES.items()],
    }
    with open(split_dir / "_annotations.coco.json", "w") as f:
        json.dump(coco, f, indent=2)
    print(split_dir.name, ":", len(images), "images,", len(annotations), "boxes")

tasks = sorted(all_tasks, key=lambda t: t["data"]["image"])
cut = int(len(tasks) * (1 - VALID_FRACTION))

build_split(tasks[:cut], OUTPUT_DIR / "train")
build_split(tasks[cut:], OUTPUT_DIR / "valid")