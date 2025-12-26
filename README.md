# 🖐️ Hand Tracking AI

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8%2B-green.svg)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10%2B-orange.svg)](https://mediapipe.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Real-time hand tracking application with finger counting and gesture recognition using MediaPipe and OpenCV. Perfect for computer vision projects, gesture-based control systems, and interactive applications.

## ✨ Features

- 🎯 **Real-time Hand Detection** - Track up to 2 hands simultaneously with high accuracy
- 🔢 **Finger Counting** - Accurate detection of extended fingers (0-5) for each hand
- 👋 **Gesture Recognition** - Recognize common gestures:
  - ✌️ Peace Sign
  - 👍 Thumbs Up
  - 👌 OK Sign
  - ✊ Fist
  - ✋ Open Palm
  - ☝️ Pointing
  - 🖕 Middle Finger
- 📏 **Hand Distance Measurement** - Calculate distance between two hands in real-time
- 🎥 **Video Recording** - Record your hand tracking sessions
- ⚡ **Performance Metrics** - Live FPS counter with averaging
- 🎨 **Visual Overlays** - Color-coded landmarks and connections
- ⚙️ **Configurable Settings** - Customize camera resolution, detection confidence, and more
- 📝 **Comprehensive Logging** - Debug mode for troubleshooting

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Webcam or camera device
- Windows/Linux/macOS

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Aomine01/handTrackingAi.git
   cd handTrackingAi
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

That's it! The application will start and open your default camera.

## 📖 Usage

### Basic Usage

Run with default settings:
```bash
python main.py
```

### Command-Line Options

```bash
python main.py [options]

Options:
  --camera INDEX          Camera index (default: 0)
  --width WIDTH          Frame width (default: 1280)
  --height HEIGHT        Frame height (default: 720)
  --no-gestures          Disable gesture recognition
  --record FILENAME      Record output to video file
  --debug                Enable debug mode with verbose logging
  -h, --help             Show help message
```

### Examples

Use a different camera:
```bash
python main.py --camera 1
```

Use Full HD resolution:
```bash
python main.py --width 1920 --height 1080
```

Record your session:
```bash
python main.py --record session.mp4
```

Disable gesture recognition for better performance:
```bash
python main.py --no-gestures
```

Enable debug logging:
```bash
python main.py --debug
```

### Keyboard Controls

- **Q** - Quit the application
- **R** - Toggle recording (when `--record` is specified)

## 🏗️ Project Structure

```
handTrackingAi/
├── main.py              # Main application entry point
├── hand_tracker.py      # HandTracker class with core logic
├── gestures.py          # Gesture recognition module
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
├── LICENSE             # MIT License
└── .gitignore          # Git ignore rules
```

## 🎨 Gesture Reference

| Gesture | Description | Fingers Up |
|---------|-------------|------------|
| 🖕 Middle Finger | Only middle finger extended | Middle |
| ✌️ Peace | Index and middle fingers extended | Index, Middle |
| 👍 Thumbs Up | Only thumb extended | Thumb |
| 👌 OK Sign | Middle, ring, and pinky extended | Middle, Ring, Pinky |
| ✊ Fist | All fingers closed | None |
| ✋ Open Palm | All fingers extended | All |
| ☝️ Pointing | Only index finger extended | Index |

## ⚙️ Configuration

Modify `config.py` to customize settings:

```python
# Camera Settings
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# MediaPipe Settings
MAX_NUM_HANDS = 2
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.5

# Display Colors (BGR format)
FPS_COLOR = (255, 0, 0)  # Blue
TEXT_COLOR = (0, 255, 0)  # Green
LANDMARK_COLOR = (0, 255, 0)  # Green
```

## 🔧 Troubleshooting

### Camera not opening

- **Issue**: `Cannot open camera 0`
- **Solution**: Try a different camera index: `python main.py --camera 1`
- **Solution**: Check if another application is using the camera

### Low FPS

- **Issue**: Frame rate is too low
- **Solution**: Reduce resolution: `python main.py --width 640 --height 480`
- **Solution**: Disable gestures: `python main.py --no-gestures`
- **Solution**: Reduce `MAX_NUM_HANDS` in `config.py`

### Inaccurate detection

- **Issue**: Hands not detected or gestures misrecognized
- **Solution**: Improve lighting conditions
- **Solution**: Adjust `MIN_DETECTION_CONFIDENCE` in `config.py`
- **Solution**: Keep hands within camera frame

### Import errors

- **Issue**: `ModuleNotFoundError`
- **Solution**: Reinstall dependencies: `pip install -r requirements.txt --upgrade`

## 🧪 Technical Details

### Architecture

The application follows a modular object-oriented design:

- **HandTracker**: Core class managing MediaPipe integration, hand detection, and tracking
- **GestureRecognizer**: Gesture detection logic based on finger states
- **Configuration**: Centralized settings management

### Performance

- **Detection**: MediaPipe Hands model with configurable confidence thresholds
- **FPS**: Averaged over 10 frames for stable display
- **Optimization**: Efficient BGR to RGB conversion and minimal overhead

### Dependencies

- **opencv-python**: Camera handling and image processing
- **mediapipe**: Google's ML solution for hand tracking
- **numpy**: Numerical operations

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Ideas for Contributions

- Add more gesture types
- Implement gesture-based controls (volume, brightness, etc.)
- Add hand tracking statistics and analytics
- Create a GUI for easier configuration
- Add support for more cameras
- Improve gesture recognition accuracy

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [MediaPipe](https://mediapipe.dev/) by Google for the hand tracking solution
- [OpenCV](https://opencv.org/) for computer vision capabilities
- The open-source community for inspiration and support

## 📧 Contact

**SHAROFIDDIN** - [@Aomine01](https://github.com/Aomine01)

Project Link: [https://github.com/Aomine01/handTrackingAi](https://github.com/Aomine01/handTrackingAi)

---

<p align="center">Made with ❤️ by SHAROFIDDIN</p>
<p align="center">⭐ Star this repository if you find it helpful!</p>
