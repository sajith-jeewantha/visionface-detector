import cv2 as cv
from detector import FaceDetector


def detect_faces_in_video(video_path: str) -> None:
    capture = cv.VideoCapture(video_path)

    if not capture.isOpened():
        raise RuntimeError(
            f"Cannot open video: {video_path}"
        )

    detector = FaceDetector()

    try:
        while True:
            success, frame = capture.read()

            if not success:
                break

            faces = detector.detect_faces(frame)

            detector.draw_faces(frame, faces)

            cv.imshow("Video Face Detection", frame)

            if cv.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        capture.release()
        cv.destroyAllWindows()


if __name__ == "__main__":
    detect_faces_in_video("../videos/video1.mp4")