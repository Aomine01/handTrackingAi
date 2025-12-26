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
        'POINTING': '☝️ Pointing',
        'MIDDLE_FINGER': '🖕 Middle Finger'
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
        # Middle Finger - Only middle finger up (check this FIRST for priority)
        # Pattern [0, 0, 1, 0, 0] = ideal (thumb down)
        # Pattern [1, 0, 1, 0, 0] = fallback (thumb sometimes detected)
        if fingers_up == [0, 0, 1, 0, 0] or fingers_up == [1, 0, 1, 0, 0]:
            return GestureRecognizer.GESTURES['MIDDLE_FINGER']
        
        # Pointing - Only index finger up
        if fingers_up == [0, 1, 0, 0, 0]:
            return GestureRecognizer.GESTURES['POINTING']
        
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
        
        # Thumb - use distance-based detection (works for both palm and back of hand)
        # Compare distance between thumb tip and index MCP vs thumb IP and index MCP
        thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
        thumb_ip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP]
        index_mcp = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_MCP]
        
        # Calculate distances
        dist_tip_to_index = ((thumb_tip.x - index_mcp.x)**2 + (thumb_tip.y - index_mcp.y)**2)**0.5
        dist_ip_to_index = ((thumb_ip.x - index_mcp.x)**2 + (thumb_ip.y - index_mcp.y)**2)**0.5
        
        # Thumb is up if tip is farther from index MCP than the IP joint
        thumb_up = dist_tip_to_index > dist_ip_to_index
        fingers_up.append(1 if thumb_up else 0)
        
        # Other fingers - compare Y coordinates (tip vs PIP joint)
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
