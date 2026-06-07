from pathlib import Path
import cv2 as cv
from detector import FaceDetector


def detect_faces_in_image(image_path: str) -> None:
    image = cv.imread(image_path)

    if image is None:
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    detector = FaceDetector()

    faces = detector.detect_faces(image)

    print(f"Detected Faces: {len(faces)}")

    detector.draw_faces(image, faces)

    cv.imshow("Face Detection", image)

    cv.waitKey(0)
    cv.destroyAllWindows()


if __name__ == "__main__":
    detect_faces_in_image("../images/image1.jpg")