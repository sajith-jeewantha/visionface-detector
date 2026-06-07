# Vision Face Detector

A Python and OpenCV-based face detection system for images, videos, and live webcam streams.

## Features

* Detect faces in images
* Detect faces in video files
* Real-time webcam face detection
* Draw bounding boxes around detected faces
* Lightweight and fast
* Easy to customize and extend

## Technologies Used

* Python 3.14
* OpenCV 4.13.0.92
* Numpy 2.4.6

## Project Structure

```text
visionface-detector/
│
├── assets/
│   └── screenshots/
│
├── images/
├── videos/
│
├── src/
│   ├── detector.py
│   ├── image_detector.py
│   ├── video_detector.py
│   └── webcam_detector.py
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sajith-jeewantha/visionface-detector.git

cd visionface-detector
```

## Requirements

```text
opencv-python
```

Install dependencies:

```bash
pip install -r requirements.txt
```

OR install manually:

```bash
pip install opencv-python
```

## Usage

### Image Face Detection

```bash
python image_face_detection.py
```

### Video Face Detection

```bash
python video_face_detection.py
```

### Webcam Face Detection

```bash
python webcam_face_detection.py
```

## Example Output

### Image Detection

![Image Detection Screenshot](assets/screenshots/image-detection-screenshot.png)

### Video Detection

![Video Detection Screenshot](assets/screenshots/video-detection-screenshot.png)

## Future Improvements

* Face recognition
* Face tracking
* Emotion detection
* Age and gender estimation
* Deep learning-based detection (YOLO, SSD, MTCNN)

## Contributing

Contributions are welcome. Feel free to open issues and submit pull requests.

## License

This project is licensed under the MIT License.
