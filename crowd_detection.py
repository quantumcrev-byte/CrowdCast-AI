import cv2
from ultralytics import YOLO

# Load AI model
model = YOLO("yolov8n.pt")

def detect_people(video_path):

    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        raise ValueError("Cannot open video")

    total_frames = 0
    people_counts = []

    while True:
        success, frame = video.read()

        if not success:
            break

        results = model(frame, verbose=False)

        people_count = 0

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])

                # Class 0 represents a person
                if class_id == 0:
                    people_count += 1

        people_counts.append(people_count)
        total_frames += 1

    video.release()

    average_people = (
        round(sum(people_counts) / len(people_counts), 2)
        if people_counts else 0
    )

    return {
        "total_frames": total_frames,
        "average_people": average_people
    }
