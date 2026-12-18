import sys
import cv2
from time import perf_counter
from rfdetr import RFDETRLarge
from trackers import ByteTrackTracker

TARGET_SIZE = 960
VIDEO_PATH = "data/rugby2.mp4"
MODEL_PATH = "data/models/rugby_large_v1.pth"
SAMPLE_EVERY = 6

exit_val = ord("q")

video = cv2.VideoCapture(VIDEO_PATH)
model = RFDETRLarge.from_checkpoint(MODEL_PATH)
tracker = ByteTrackTracker(frame_rate=video.get(cv2.CAP_PROP_FPS) / SAMPLE_EVERY)
predictor = model.inference()

PLAYER_ID = model.class_names.index("player")
BALL_ID = model.class_names.index("ball")
REFEREE_ID = model.class_names.index("referee")

times = []
tracker_times = []
frames_with_ball = 0
index = 0

if not video.isOpened():
    print(f"Couldn't open {VIDEO_PATH}")
    sys.exit()
else:
    print(VIDEO_PATH)

print(model.class_names)

while True:
    ok = video.grab()
    if not ok:
        break

    ok, frame = video.retrieve()
    if index % SAMPLE_EVERY == 0:
        x_axis = frame.shape[1]
        frame = cv2.resize(frame, dsize=None, fx=TARGET_SIZE/x_axis, fy=TARGET_SIZE/x_axis, interpolation=cv2.INTER_AREA)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        start = perf_counter()
        detections = predictor.predict(rgb, threshold=0.1)
        end = perf_counter()
        ms = 1000 * (end - start)
        times.append(ms)

        players = detections[(detections.class_id == PLAYER_ID) & (detections.confidence > 0.5)]
        balls = detections[(detections.class_id == BALL_ID) & (detections.confidence > 0.3)]
        referees = detections[(detections.class_id == REFEREE_ID) & (detections.confidence > 0.5)]

        track_start = perf_counter()
        players = tracker.update(players)
        track_end = perf_counter()
        tracker_ms = 1000 * (track_end - track_start)
        tracker_times.append(tracker_ms)

        people_count = len(players)
        for box, tracker_id in zip(players.xyxy, players.tracker_id):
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

        for box, conf in zip(referees.xyxy, referees.confidence):
            x1, y1, x2, y2 = box.astype(int)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255,0,255), 2)
            cv2.putText(frame, f"#{conf:.2f}", (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,255,0), 1)

        cv2.putText(frame, f"MS: {ms:.0f}  People: {people_count}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)

        cv2.imshow("Tracker", frame)

        key = cv2.waitKey(1)

    index += 1

average = sum(times[5:]) / len(times[5:])
tracker_average = sum(tracker_times[5:]) / len(tracker_times[5:])
ball_percent = 100 * frames_with_ball / len(times)
print(f"V1_large's average: {average:.0f} ms per frame (without the first 5 frames)")
print(f"Tracker average: {tracker_average:.1f} ms")
print(f"Balls found: {ball_percent:.1f}%")

print("Exited the program")
video.release()
cv2.destroyAllWindows()