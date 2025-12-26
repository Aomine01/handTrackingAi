"""
Configuration settings for Hand Tracking application.
"""

# Camera Settings
DEFAULT_CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# MediaPipe Settings
MAX_NUM_HANDS = 2
MIN_DETECTION_CONFIDENCE = 0.6  # Lowered for better FPS
MIN_TRACKING_CONFIDENCE = 0.5
STATIC_IMAGE_MODE = False

# Display Settings
WINDOW_NAME = "Hand Tracking - Press 'q' to quit"
FPS_FONT = 1  # cv2.FONT_HERSHEY_SIMPLEX
FPS_FONT_SCALE = 1.5  # Increased for better visibility
FPS_FONT_THICKNESS = 4  # Increased for better visibility
FPS_COLOR = (255, 0, 0)  # BGR: Blue
FPS_POSITION = (10, 80)

TEXT_FONT = 1  # cv2.FONT_HERSHEY_SIMPLEX
TEXT_FONT_SCALE = 1.2  # Increased for better visibility
TEXT_FONT_THICKNESS = 3  # Increased for better visibility
TEXT_COLOR = (0, 255, 0)  # BGR: Green

LANDMARK_COLOR = (0, 255, 0)  # BGR: Green
CONNECTION_COLOR = (255, 0, 255)  # BGR: Magenta

# Performance Settings
FPS_AVERAGING_WINDOW = 10

# Recording Settings
RECORDING_CODEC = 'mp4v'
RECORDING_FPS = 20.0
