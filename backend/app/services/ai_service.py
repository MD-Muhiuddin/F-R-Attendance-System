import face_recognition
import numpy as np
import base64
import cv2
import os

class AIService:
    @staticmethod
    def decode_image(b64_str):
        """Decodes base64 string to an OpenCV image with padding and prefix handling."""
        if not b64_str: 
            return None
        
        # Requirement: Handle 'Data URL' prefixes (e.g., data:image/jpeg;base64,...)
        if "," in b64_str: 
            b64_str = b64_str.split(",")[1]
        
        # Requirement: Fix 'Incorrect padding' errors automatically
        missing_padding = len(b64_str) % 4
        if missing_padding:
            b64_str += "=" * (4 - missing_padding)
            
        try:
            data = base64.b64decode(b64_str)
            return cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
        except Exception:
            return None

    @staticmethod
    def get_test_image_base64():
        """Simulates a live capture by reading the test image and returning a Data URL."""
        path = "/src/testData/faceImage.jpg"
        if os.path.exists(path):
            with open(path, "rb") as f:
                encoded_str = base64.b64encode(f.read()).decode()
                # Adding the header makes it a valid Data URL for web browsers
                return f"data:image/jpeg;base64,{encoded_str}"
        return None

    @staticmethod
    def get_face_encoding(frame):
        """Extracts a single 128D encoding from a frame for enrollment."""
        if frame is None: 
            return None
            
        # Convert BGR (OpenCV default) to RGB (face_recognition requirement)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb_frame, model="hog")
        encodings = face_recognition.face_encodings(rgb_frame, locations)
        
        # Return the first face found as a list for database serialization
        return encodings[0].tolist() if encodings else None

    @staticmethod
    def get_all_faces(img):
        """Detects and encodes all faces found in an image for recognition."""
        if img is None:
            return [], []
        rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        locs = face_recognition.face_locations(rgb_img, model="hog")
        encs = face_recognition.face_encodings(rgb_img, locs)
        return locs, encs

    @staticmethod
    def find_match(live_enc, known_employees):
        """
        Returns: (Employee Object or None, distance)
        """
        if not known_employees: 
            return None, 1.0
            
        known_encs = [np.array(e.face_encoding) for e in known_employees]
        live_enc_np = np.array(live_enc)
        
        # Calculate Euclidean distance
        dists = face_recognition.face_distance(known_encs, live_enc_np)
        best_idx = np.argmin(dists)
        min_dist = float(dists[best_idx])
        
        # 0.6 is standard; 0.5 is stricter for higher security
        if min_dist < 0.5:
            # RETURN THE OBJECT, NOT JUST THE NAME
            return known_employees[best_idx], min_dist
            
        return None, min_dist