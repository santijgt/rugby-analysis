import cv2
import sys
from pathlib import Path

VIDEO_PATH = "data/rugby3.mp4"
OUTPUT_DIR = Path("data/frames/rugby3/")
EVERY_SECONDS = 5
video = cv2.VideoCapture(VIDEO_PATH)
index = 0
kept = 0


if not video.isOpened():
    print(f"Couldn't open {VIDEO_PATH}")
    sys.exit()
else:
    print(VIDEO_PATH)

fps = video.get(cv2.CAP_PROP_FPS)
step = round(fps * EVERY_SECONDS)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

while True:
    ok = video.grab()
    if not ok:
        break

    if index % step == 0:
        ok, frame = video.retrieve()
        path = OUTPUT_DIR / f"rugby3_{index:06d}.jpg"
        cv2.imwrite(str(path), frame)
        kept += 1
    index += 1

print(f"Saved {kept} frames")

print("Exited the program")
video.release()