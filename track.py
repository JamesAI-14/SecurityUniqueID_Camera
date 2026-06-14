import cv2
from ultralytics import YOLO
from boxmot.trackers.tracker_zoo import create_tracker, get_tracker_config
from pathlib import Path
from database import init_db, log_detection
import yaml

model = YOLO("yolov8n.pt")

# Load default parameters for deepocsort
config_path = get_tracker_config("deepocsort")
with open(config_path, "r") as f:
    yaml_config = yaml.safe_load(f)
    tracker_args = {k: v["default"] for k, v in yaml_config.items()}

# Override specific parameters
tracker_args["max_age"] = 60        # remember a lost track for 60 frames before dropping it
tracker_args["min_hits"] = 1        # confirm a track after just 1 detection
tracker_args["iou_thresh"] = 0.2    # more lenient matching (note: parameter name is iou_thresh)

tracker = create_tracker(
    tracker_type="deepocsort",
    reid_weights=Path("osnet_x0_25_msmt17.pt"),
    device="cpu",
    half=False,
    per_class=False,
    evolve_param_dict=tracker_args
)

init_db()
CAMERA_NAME = "CAM-A"
frame_count = 0

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("No webcam found, exiting.")
    exit()

print("Press Q to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1
    results = model(frame, classes=[0], verbose=False)
    dets = results[0].boxes.data.cpu().numpy()

    tracks = tracker.update(dets, frame)

    if tracks is not None:
        for track in tracks:
            x1, y1, x2, y2, track_id, conf, cls, _ = track
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            pid = f"P-{int(track_id):03d}"

            # Log every 30 frames to avoid spamming the database
            if frame_count % 30 == 0:
                log_detection(pid, CAMERA_NAME, round(float(conf), 2))

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, pid, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Person Re-ID", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()