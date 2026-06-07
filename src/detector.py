from pathlib import Path
import cv2 as cv


class FaceDetector:
    CASCADE_FILE = "haarcascade_frontalface_default.xml"

    def __init__(self):
        cascade_path = Path(cv.data.haarcascades) / self.CASCADE_FILE

        self.face_cascade = cv.CascadeClassifier(str(cascade_path))

        if self.face_cascade.empty():
            raise RuntimeError(
                f"Failed to load Haar Cascade: {cascade_path}"
            )

    def detect_faces(self, frame):
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

        return self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )

    @staticmethod
    def draw_faces(frame, faces):
        for x, y, w, h in faces:
            cv.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 0, 255),
                2
            )

        return frame