"""
HandTracker class - Main hand tracking and detection logic.
"""

import cv2
import mediapipe as mp
import time
import math
from gestures import GestureRecognizer
import config


class HandTracker:
    """
    Hand tracking system using MediaPipe.
    Provides finger counting, gesture recognition, and hand distance measurement.
    """
    
    def __init__(self):
        """Initialize HandTracker with MediaPipe solutions."""
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=config.STATIC_IMAGE_MODE,
            max_num_hands=config.MAX_NUM_HANDS,
            min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.gesture_recognizer = GestureRecognizer()
        
        # FPS tracking
        self.pTime = 0
        self.fps_list = []
        
        # Recording
        self.is_recording = False
        self.video_writer = None
    
    def process_frame(self, frame):
        """
        Process a single frame for hand detection.
        
        Args:
            frame: BGR image from camera
            
        Returns:
            tuple: (processed_frame, results)
        """
        # Convert to RGB for MediaPipe
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        
        return frame, results
    
    def count_fingers(self, hand_landmarks, hand_type):
        """
        Count the number of fingers that are up.
        
        Args:
            hand_landmarks: MediaPipe hand landmarks
            hand_type: "Right" or "Left"
            
        Returns:
            int: Number of fingers up (0-5)
        """
        fingers_state = self.gesture_recognizer.get_fingers_state(hand_landmarks, hand_type)
        return sum(fingers_state)
    
    def recognize_gesture(self, hand_landmarks, hand_type):
        """
        Recognize the current hand gesture.
        
        Args:
            hand_landmarks: MediaPipe hand landmarks
            hand_type: "Right" or "Left"
            
        Returns:
            str: Gesture name
        """
        fingers_state = self.gesture_recognizer.get_fingers_state(hand_landmarks, hand_type)
        return self.gesture_recognizer.recognize_gesture(fingers_state, hand_type)
    
    def calculate_distance(self, landmark1, landmark2, frame_width, frame_height):
        """
        Calculate Euclidean distance between two landmarks.
        
        Args:
            landmark1: First landmark
            landmark2: Second landmark
            frame_width: Frame width in pixels
            frame_height: Frame height in pixels
            
        Returns:
            float: Distance in pixels
        """
        x1, y1 = int(landmark1.x * frame_width), int(landmark1.y * frame_height)
        x2, y2 = int(landmark2.x * frame_width), int(landmark2.y * frame_height)
        
        distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        return distance
    
    def draw_hand_info(self, frame, results, show_gestures=True):
        """
        Draw hand landmarks and information on frame.
        
        Args:
            frame: BGR image
            results: MediaPipe results
            show_gestures: Whether to show gesture recognition
            
        Returns:
            frame: Annotated frame
        """
        if results.multi_hand_landmarks:
            hand_data = []
            
            for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                # Get hand type
                hand_type = results.multi_handedness[idx].classification[0].label
                
                # Draw landmarks and connections
                self.mp_drawing.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.mp_drawing.DrawingSpec(color=config.LANDMARK_COLOR, thickness=2, circle_radius=2),
                    self.mp_drawing.DrawingSpec(color=config.CONNECTION_COLOR, thickness=2)
                )
                
                # Count fingers
                finger_count = self.count_fingers(hand_landmarks, hand_type)
                
                # Recognize gesture
                gesture = "N/A"
                if show_gestures:
                    gesture = self.recognize_gesture(hand_landmarks, hand_type)
                
                # Store hand data
                hand_data.append({
                    'index': idx,
                    'type': hand_type,
                    'fingers': finger_count,
                    'gesture': gesture,
                    'landmarks': hand_landmarks
                })
                
                # Display info
                y_position = 150 + idx * 80
                cv2.putText(frame, f'Hand {idx + 1} ({hand_type})',
                           (10, y_position), config.TEXT_FONT, config.TEXT_FONT_SCALE,
                           config.TEXT_COLOR, config.TEXT_FONT_THICKNESS)
                
                cv2.putText(frame, f'Fingers: {finger_count}',
                           (10, y_position + 30), config.TEXT_FONT, config.TEXT_FONT_SCALE,
                           config.TEXT_COLOR, config.TEXT_FONT_THICKNESS)
                
                if show_gestures:
                    cv2.putText(frame, f'Gesture: {gesture}',
                               (10, y_position + 60), config.TEXT_FONT, config.TEXT_FONT_SCALE,
                               config.TEXT_COLOR, config.TEXT_FONT_THICKNESS)
            
            # If two hands detected, calculate distance between them
            if len(hand_data) == 2:
                h, w, _ = frame.shape
                wrist1 = hand_data[0]['landmarks'].landmark[self.mp_hands.HandLandmark.WRIST]
                wrist2 = hand_data[1]['landmarks'].landmark[self.mp_hands.HandLandmark.WRIST]
                
                distance = self.calculate_distance(wrist1, wrist2, w, h)
                
                cv2.putText(frame, f'Distance: {int(distance)}px',
                           (10, 400), config.TEXT_FONT, config.TEXT_FONT_SCALE,
                           (0, 165, 255), config.TEXT_FONT_THICKNESS)
        
        return frame
    
    def calculate_fps(self):
        """
        Calculate and return current FPS.
        
        Returns:
            int: Average FPS
        """
        cTime = time.time()
        fps = 1 / (cTime - self.pTime) if self.pTime != 0 else 0
        self.pTime = cTime
        
        self.fps_list.append(fps)
        if len(self.fps_list) > config.FPS_AVERAGING_WINDOW:
            self.fps_list.pop(0)
        
        avg_fps = sum(self.fps_list) / len(self.fps_list) if self.fps_list else 0
        return int(avg_fps)
    
    def draw_fps(self, frame):
        """
        Draw FPS counter on frame.
        
        Args:
            frame: BGR image
            
        Returns:
            frame: Annotated frame
        """
        fps = self.calculate_fps()
        cv2.putText(frame, f'FPS: {fps}',
                   config.FPS_POSITION, config.FPS_FONT, config.FPS_FONT_SCALE,
                   config.FPS_COLOR, config.FPS_FONT_THICKNESS)
        return frame
    
    def start_recording(self, filename, frame_width, frame_height):
        """
        Start recording video output.
        
        Args:
            filename: Output video filename
            frame_width: Frame width
            frame_height: Frame height
        """
        fourcc = cv2.VideoWriter_fourcc(*config.RECORDING_CODEC)
        self.video_writer = cv2.VideoWriter(
            filename, fourcc, config.RECORDING_FPS, (frame_width, frame_height)
        )
        self.is_recording = True
        print(f"Recording started: {filename}")
    
    def stop_recording(self):
        """Stop recording video output."""
        if self.video_writer:
            self.video_writer.release()
            self.video_writer = None
            self.is_recording = False
            print("Recording stopped")
    
    def write_frame(self, frame):
        """
        Write frame to video file if recording.
        
        Args:
            frame: BGR image
        """
        if self.is_recording and self.video_writer:
            self.video_writer.write(frame)
    
    def release(self):
        """Release resources."""
        self.hands.close()
        if self.is_recording:
            self.stop_recording()
