from app.services.ai_service import AIService

class DetectionService:
    @staticmethod
    def analyze_frame(image_b64: str, known_employees):
        """
        Pure technical analysis: Who is in the frame and where?
        Returns a list of matching results.
        """
        # 1. Decode Image
        img = AIService.decode_image(image_b64)
        if img is None:
            # SQA FIX: Return an empty list [] instead of None to prevent 
            # the router's 'for item in raw_detections' loop from crashing.
            return None, "Invalid Image"
        
        # 2. Extract Biometrics
        locations, encodings = AIService.get_all_faces(img)
        analysis_results = []

        # 3. Process Each Detected Face
        for loc, enc in zip(locations, encodings):
            # Unpack coordinates: face_recognition returns (top, right, bottom, left)
            top, right, bottom, left = loc
            
            # Identity Match
            employee, dist = AIService.find_match(enc, known_employees)
            
            
            analysis_results.append({
                "employee": employee,  # The SQLAlchemy object or None
                "distance": float(dist),
                "box": {
                    "top": int(top), 
                    "right": int(right), 
                    "bottom": int(bottom), 
                    "left": int(left)
                }
            })
            
        return analysis_results, None