"""
Hand Tracking Application
Real-time hand tracking with finger counting and gesture recognition.

Usage:
    python main.py [options]

Options:
    --camera INDEX          Camera index (default: 0)
    --width WIDTH          Frame width (default: 1280)
    --height HEIGHT        Frame height (default: 720)
    --no-gestures          Disable gesture recognition
    --record FILENAME      Record output to video file
    --debug                Enable debug mode with verbose logging
"""

import cv2
import argparse
import sys
import logging
from hand_tracker import HandTracker
import config


def parse_arguments():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Real-time Hand Tracking with Gesture Recognition',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                          # Run with default settings
  python main.py --camera 1               # Use camera index 1
  python main.py --width 1920 --height 1080  # Use Full HD resolution
  python main.py --record output.mp4      # Record to video file
  python main.py --no-gestures            # Disable gesture recognition
  python main.py --debug                  # Enable debug logging
        """
    )
    
    parser.add_argument('--camera', type=int, default=config.DEFAULT_CAMERA_INDEX,
                       help=f'Camera index (default: {config.DEFAULT_CAMERA_INDEX})')
    parser.add_argument('--width', type=int, default=config.FRAME_WIDTH,
                       help=f'Frame width (default: {config.FRAME_WIDTH})')
    parser.add_argument('--height', type=int, default=config.FRAME_HEIGHT,
                       help=f'Frame height (default: {config.FRAME_HEIGHT})')
    parser.add_argument('--no-gestures', action='store_true',
                       help='Disable gesture recognition')
    parser.add_argument('--record', type=str, metavar='FILENAME',
                       help='Record output to video file')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug mode')
    
    return parser.parse_args()


def setup_logging(debug=False):
    """Configure logging based on debug flag."""
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )


def initialize_camera(camera_index, width, height):
    """
    Initialize camera with specified settings.
    
    Args:
        camera_index: Camera device index
        width: Frame width
        height: Frame height
        
    Returns:
        cv2.VideoCapture: Initialized camera object
        
    Raises:
        IOError: If camera cannot be opened
    """
    logging.info(f"Initializing camera {camera_index} with resolution {width}x{height}")
    
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        raise IOError(f"Cannot open camera {camera_index}. Please check your camera connection.")
    
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    
    # Verify actual resolution
    actual_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    actual_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    if actual_width != width or actual_height != height:
        logging.warning(f"Requested resolution {width}x{height} not available. Using {actual_width}x{actual_height}")
    
    return cap


def main():
    """Main application loop."""
    # Parse arguments
    args = parse_arguments()
    
    # Setup logging
    setup_logging(args.debug)
    
    logging.info("Starting Hand Tracking Application")
    logging.info(f"Gesture Recognition: {'Disabled' if args.no_gestures else 'Enabled'}")
    
    # Initialize camera
    try:
        cap = initialize_camera(args.camera, args.width, args.height)
    except IOError as e:
        logging.error(f"Camera initialization failed: {e}")
        sys.exit(1)
    
    # Get actual frame dimensions
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    # Initialize hand tracker
    tracker = HandTracker()
    
    # Start recording if requested
    if args.record:
        tracker.start_recording(args.record, frame_width, frame_height)
    
    logging.info("Application ready. Press 'q' to quit, 'r' to toggle recording")
    
    try:
        while True:
            # Capture frame
            success, frame = cap.read()
            if not success:
                logging.error("Failed to capture frame from camera")
                break
            
            # Flip frame horizontally for mirror effect (more intuitive)
            frame = cv2.flip(frame, 1)
            
            # Process frame
            frame, results = tracker.process_frame(frame)
            
            # Draw hand information
            frame = tracker.draw_hand_info(frame, results, show_gestures=not args.no_gestures)
            
            # Draw FPS
            frame = tracker.draw_fps(frame)
            
            # Write to recording if active
            tracker.write_frame(frame)
            
            # Display
            cv2.imshow(config.WINDOW_NAME, frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                logging.info("Quit requested by user")
                break
            elif key == ord('r') and args.record:
                # Toggle recording
                if tracker.is_recording:
                    tracker.stop_recording()
                else:
                    tracker.start_recording(args.record, frame_width, frame_height)
    
    except KeyboardInterrupt:
        logging.info("Interrupted by user")
    
    except Exception as e:
        logging.error(f"Unexpected error: {e}", exc_info=args.debug)
    
    finally:
        # Cleanup
        logging.info("Cleaning up resources")
        tracker.release()
        cap.release()
        cv2.destroyAllWindows()
        logging.info("Application terminated")


if __name__ == '__main__':
    main()
