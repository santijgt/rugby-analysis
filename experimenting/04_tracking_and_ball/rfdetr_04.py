import sys
import cv2
from time import perf_counter
from rfdetr import RFDETRNano, RFDETRSmall
from rfdetr.assets.coco_classes import COCO_CLASSES
from trackers import ByteTrackTracker

TARGET_SIZE = 960
VIDEO_PATH = "data/rugby.mp4"
MODEL_CLASS = RFDETRNano
PERSON_ID = 1
BALL_ID = 37
BALL_THRESHOLD = 0.3
run = True
exit_val = ord("q")
video = cv2.VideoCapture(VIDEO_PATH)
model = MODEL_CLASS()
tracker = ByteTrackTracker(frame_rate=30)
predictor = model.inference()
times = []
tracker_times = []
frames_with_ball = 0

if not video.isOpened():
    print(f"Couldn't open {VIDEO_PATH}")
    sys.exit()
else:
    print(VIDEO_PATH)


while run:
    ret, frame = video.read()

    if ret:
        x_axis = frame.shape[1]
        frame = cv2.resize(frame, dsize=None, fx=TARGET_SIZE/x_axis, fy=TARGET_SIZE/x_axis, interpolation=cv2.INTER_AREA)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        start = perf_counter()
        detections = predictor.predict(rgb, threshold=0.1)
        end = perf_counter()
        ms = 1000 * (end - start)
        times.append(ms)

        people = detections[detections.class_id == PERSON_ID]
        track_start = perf_counter()
        people = tracker.update(people)
        track_end = perf_counter()
        tracker_ms = 1000 * (track_end - track_start)
        tracker_times.append(tracker_ms)

        balls = detections[(detections.class_id == BALL_ID) & (detections.confidence > BALL_THRESHOLD)]

        people_count = len(people)
        for box, tracker_id in zip(people.xyxy, people.tracker_id):
            if tracker_id == -1:
                continue
            x1, y1, x2, y2 = box.astype(int)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(frame, f"#{tracker_id}", (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,255,0), 1)

        if len(balls) > 0:
            frames_with_ball += 1
        for box, conf in zip(balls.xyxy, balls.confidence):
            x1, y1, x2, y2 = box.astype(int)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,255), 2)
            cv2.putText(frame, f"{conf:.2f}", (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 1)

        cv2.putText(frame, f"MS: {ms:.0f}  People: {people_count}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)

        cv2.imshow("Tracker", frame)

        key = cv2.waitKey(1)

        if key == exit_val:
            run = False
    else:
        print(f"Video ended ({VIDEO_PATH})")
        run = False

average = sum(times[5:]) / len(times[5:])
tracker_average = sum(tracker_times[5:]) / len(tracker_times[5:])
ball_percent = 100 * frames_with_ball / len(times)
print(f"{MODEL_CLASS.__name__}'s average: {average:.0f} ms per frame (without the first 5 frames)")
print(f"Tracker average: {tracker_average:.1f} ms")
print(f"Balls found: {ball_percent:.1f}")

print("Exited the program")
video.release()
cv2.destroyAllWindows()