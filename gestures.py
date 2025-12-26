"""
Gesture recognition module for Hand Tracking application.
Defines common hand gestures and recognition logic.
"""

import mediapipe as mp

mp_hands = mp.solutions.hands


class GestureRecognizer:
    """Recognizes common hand gestures based on finger positions."""
    
    GESTURES = {
        'PEACE': '✌️ Peace',
        'THUMBS_UP': '👍 Thumbs Up',
        'OK': '👌 OK',
        'FIST': '✊ Fist',
        'OPEN_PALM': '✋ Open Palm',
        'POINTING': '☝️ Pointing'
    }
    
    @staticmethod
    def recognize_gesture(fingers_up, hand_type="Right"):
        """
        Recognize gesture based on which fingers are up.
        
        Args:
            fingers_up: List of 5 boolean values [thumb, index, middle, ring, pinky]
            hand_type: "Right" or "Left"
            
        Returns:
            str: Gesture name or "Unknown"
        """
        # Peace Sign - Index and Middle fingers up
        if fingers_up == [0, 1, 1, 0, 0]:
            return GestureRecognizer.GESTURES['PEACE']
        
        # Thumbs Up - Only thumb up
        if fingers_up == [1, 0, 0, 0, 0]:
            return GestureRecognizer.GESTURES['THUMBS_UP']
        
        # OK Sign - Thumb and index making circle, others up
        if fingers_up == [0, 0, 1, 1, 1]:
            return GestureRecognizer.GESTURES['OK']
        
        # Fist - No fingers up
        if fingers_up == [0, 0, 0, 0, 0]:
            return GestureRecognizer.GESTURES['FIST']
        
        # Open Palm - All fingers up
        if fingers_up == [1, 1, 1, 1, 1]:
            return GestureRecognizer.GESTURES['OPEN_PALM']
        
        # Pointing - Only index finger up
        if fingers_up == [0, 1, 0, 0, 0]:
            return GestureRecognizer.GESTURES['POINTING']
        
        return "Unknown"
    
    @staticmethod
    def get_fingers_state(hand_landmarks, hand_type):
        """
        Determine which fingers are up.
        
        Args:
            hand_landmarks: MediaPipe hand landmarks
            hand_type: "Right" or "Left"
            
        Returns:
            list: Boolean list [thumb, index, middle, ring, pinky]
        """
        fingers_up = []
        
        # Thumb - compare X coordinates (different logic for left/right hands)
        if hand_type == "Right":
            thumb_up = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP].x < \
                       hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP].x
        else:
            thumb_up = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP].x > \
                       hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP].x
        fingers_up.append(1 if thumb_up else 0)
        
        # Other fingers - compare Y coordinates
        finger_tips = [
            mp_hands.HandLandmark.INDEX_FINGER_TIP,
            mp_hands.HandLandmark.MIDDLE_FINGER_TIP,
            mp_hands.HandLandmark.RING_FINGER_TIP,
            mp_hands.HandLandmark.PINKY_TIP
        ]
        
        for tip in finger_tips:
            finger_up = hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y
            fingers_up.append(1 if finger_up else 0)
        
        return fingers_up
