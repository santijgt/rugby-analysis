import sys
import cv2
import numpy as np
from time import perf_counter
from rfdetr import RFDETRNano, RFDETRSmall
from rfdetr.assets.coco_classes import COCO_CLASSES
from trackers import ByteTrackTracker

TARGET_SIZE = 960
VIDEO_PATH = "data/rugby2.mp4"
MODEL_CLASS = RFDETRNano
PERSON_ID = 1
BALL_ID = 37
BALL_THRESHOLD = 0.3
HALFWAY_X = 477
NEIGHBOUR_DISTANCE = 50
MIN_GROUP = 4
CALIBRATION_FRAMES = 60
PITCH = np.array([(0, 205), (582, 205), (960, 255), (960, 540), (0, 540)], dtype=np.int32)
run = True
exit_val = ord("q")
video = cv2.VideoCapture(VIDEO_PATH)
model = MODEL_CLASS()
tracker = ByteTrackTracker(frame_rate=video.get(cv2.CAP_PROP_FPS))
predictor = model.inference()
times = []
tracker_times = []
shirt_colours = []
team_centres = None
frames_with_ball = 0
left_frames = 0
right_frames = 0
box_colour = (0, 255, 0)

if not video.isOpened():
    print(f"Couldn't open {VIDEO_PATH}")
    sys.exit()
else:
    print(VIDEO_PATH)

def print_click(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(x, y)
cv2.namedWindow("Tracker")
cv2.setMouseCallback("Tracker", print_click)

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

        play_x = None
        play_y = None
        points = []

        for box, tracker_id in zip(people.xyxy, people.tracker_id):
            x1, y1, x2, y2 = box.astype(int)

            feet_x = (x1 + x2) / 2
            feet_y = y2
            inside = cv2.pointPolygonTest(PITCH, (float(feet_x), float(feet_y)), False) >= 0
            if not inside:
                continue

            points.append((feet_x, feet_y))

            if tracker_id == -1:
                cv2.rectangle(frame, (x1, y1), (x2, y2), (128, 128, 128), 1)
                continue

            top = y1 + int(0.2 * (y2 - y1))
            bottom = y2 - int(0.5 * (y2 - y1))
            left = x1 + int(0.25 * (x2 - x1))
            right = x2 - int(0.25 * (x2 - x1))

            shirt = frame[top:bottom, left:right]
            if shirt.size > 0:
                colour = shirt.mean(axis=(0, 1))
                if team_centres is None:
                    shirt_colours.append(colour)
                else:
                    distance_0 = np.linalg.norm(colour - team_centres[0])
                    distance_1 = np.linalg.norm(colour - team_centres[1])
                    if distance_0 < distance_1:
                        team = 0
                    else:
                        team = 1

                    box_colour = team_centres[team].tolist()

            cv2.rectangle(frame, (x1, y1), (x2, y2), box_colour, 2)
            cv2.putText(frame, f"#{tracker_id}", (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.75, box_colour, 1)
            if shirt.size > 0:
                cv2.rectangle(frame, (x1, y1 - 20), (x1 + 15, y1 - 5), colour.tolist(), -1)

        if team_centres is None and len(times) == CALIBRATION_FRAMES:
            data = np.array(shirt_colours, dtype=np.float32)
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0)
            _, labels, team_centres = cv2.kmeans(data, 2, None, criteria, 10, cv2.KMEANS_PP_CENTERS)
            print("Team colours (BGR):", team_centres)

        best_group = []
        for px, py in points:
            group = []
            for qx, qy in points:
                distance = ((qx - px) ** 2 + (qy - py) ** 2) ** 0.5
                if distance < NEIGHBOUR_DISTANCE:
                    group.append((qx, qy))
            if len(group) > len(best_group):
                best_group = group

        if len(balls) > 0:
            frames_with_ball += 1

        for box, conf in zip(balls.xyxy, balls.confidence):
            x1, y1, x2, y2 = box.astype(int)

            play_x = (x1 + x2) / 2
            play_y = (y1 + y2) / 2

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,255), 2)
            cv2.putText(frame, f"{conf:.2f}", (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 1)

        if play_x is None and len(best_group) >= MIN_GROUP:
            group_x = 0
            group_y = 0
            for gx, gy in best_group:
                group_x += gx
                group_y += gy
            play_x = group_x / len(best_group)
            play_y = group_y / len(best_group)

        if play_x is not None:
            cv2.circle(frame, (int(play_x), int(play_y)), 8, (255,0,255), -1)

            if play_x < HALFWAY_X:
                left_frames += 1
            else:
                right_frames += 1

        cv2.putText(frame, f"MS: {ms:.0f}  Players: {len(points)}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0,0,255), 2)
        cv2.line(frame, (HALFWAY_X, 0), (HALFWAY_X, frame.shape[0]), (255,255,255), 1)
        cv2.polylines(frame, [PITCH], True, (255, 255, 0), 2)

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
total_play_frames = left_frames + right_frames
left_percent = 100 * left_frames / total_play_frames
right_percent = 100 * right_frames / total_play_frames

print(f"{MODEL_CLASS.__name__}'s average: {average:.0f} ms per frame (without the first 5 frames)")
print(f"Tracker average: {tracker_average:.1f} ms")
print(f"Balls found: {ball_percent:.1f}%")
print(f"Left frames count: {left_percent:.2f}%")
print(f"Right frames count: {right_percent:.2f}%")
print(f"Colours found: {team_centres}")

print("Exited the program")
video.release()
cv2.destroyAllWindows()