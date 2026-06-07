import cv2 as cv
from detector import FaceDetector


def detect_faces_from_webcam(camera_index: int = 0) -> None:
    capture = cv.VideoCapture(camera_index)

    if not capture.isOpened():
        raise RuntimeError(
            "Cannot access webcam"
        )

    detector = FaceDetector()

    try:
        while True:
            success, frame = capture.read()

            if not success:
                print("Failed to read frame")
                break

            faces = detector.detect_faces(frame)

            detector.draw_faces(frame, faces)

            cv.imshow("Webcam Face Detection", frame)

            key = cv.waitKey(1) & 0xFF

            if key == ord("q"):
                break

    finally:
        capture.release()
        cv.destroyAllWindows()


if __name__ == "__main__":
    detect_faces_from_webcam()