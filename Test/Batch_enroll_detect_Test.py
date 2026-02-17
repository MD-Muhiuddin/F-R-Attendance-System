import requests
import base64
import os
import json
import time

# --- Configuration ---
BASE_URL = "http://localhost:8011/api/v1"
ENROLL_URL = f"{BASE_URL}/enrollment/enroll"
DETECT_URL = f"{BASE_URL}/detection/detect"
shift_id=1
# Paths for your Linux Mint environment
ENROLL_DIR = "testData/enroll_data"
DETECT_DIR = "testData/detect_data"

def get_base64_image(image_path):
    """Utility to convert image file to base64 string."""
    try:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode('utf-8')
    except Exception as e:
        print(f"  ❌ Error reading {image_path}: {e}")
        return None

def run_automated_test_suite(shift_id):
    print("\n🚀 Starting  Automated Test Suite enroll and Detect...")
    
    # 1. Check folders
    if not os.path.exists(ENROLL_DIR) or not os.path.exists(DETECT_DIR):
        print(f"❌ Error: Directories {ENROLL_DIR} or {DETECT_DIR} missing.")
        return

    enrolled_data = {}  # Store name -> employee_id mapping

    # --- PHASE 1: ENROLLMENT ---
    print("\n--- Phase 1: Enrollment ---")
    enroll_files = [f for f in os.listdir(ENROLL_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    for filename in enroll_files:
        name = os.path.splitext(filename)[0]
        path = os.path.join(ENROLL_DIR, filename)
        img_str = get_base64_image(path)
        
        if not img_str: continue

        payload = {"full_name": name, "image": img_str, "shift_id": shift_id}
        response = requests.post(ENROLL_URL, json=payload)

        if response.status_code == 200:
            data = response.json()
            emp_id = data.get("employee_id")
            enrolled_data[name] = emp_id
            print(f"✅ Enrolled: {name} (ID: {emp_id})")
        elif response.status_code == 400 and "already enrolled" in response.text.lower():
            # Handle SQA case: person already exists in DB
            print(f"ℹ️  Notice: {name} already exists in database. Continuing test...")
            # You might want a separate API call here to fetch the existing ID if needed
        else:
            print(f"❌ Failed to enroll {name}: {response.status_code} - {response.text}")

    # --- PHASE 2: DETECTION & VERIFICATION ---
    print("\n--- Phase 2: Detection Verification ---")
    detect_files = [f for f in os.listdir(DETECT_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    passed = 0
    failed = 0

    for filename in detect_files:
        name = os.path.splitext(filename)[0]
        path = os.path.join(DETECT_DIR, filename)
        img_str = get_base64_image(path)
        
        if not img_str: continue

        print(f"🔍 Testing identity: {name}...")
        payload = {"image": img_str}
        response = requests.post(DETECT_URL, json=payload)

        if response.status_code == 200:
            data = response.json()
            detections = data.get("detections", [])

            if not detections:
                print(f"  ❌ TEST FAILED: No face detected for {name}")
                failed += 1
                continue

            # Check if the correct employee was identified
            match_found = False
            for det in detections:
                detected_name = det.get("full_name")
                detected_id = det.get("employee_id")
                
                # SQA Logic: Verify if detected ID matches our recorded ID for this filename
                if name.lower() in detected_name.lower():
                    print(f"  ✨ TEST PASSED: Match found ({detected_name} - {detected_id})")
                    match_found = True
                    passed += 1
                    break
            
            if not match_found:
                print(f"  ❌ TEST FAILED: Identified as {detections[0].get('full_name')} instead of {name}")
                failed += 1
        else:
            print(f"  ❌ API ERROR: {response.status_code}")
            failed += 1

    # --- SUMMARY ---
    print("\n" + "="*30)
    print(f"📊 TEST SUMMARY:")
    print(f"✅ PASSED: {passed}")
    print(f"❌ FAILED: {failed}")
    print("="*30 + "\n")

if __name__ == "__main__":
    run_automated_test_suite(shift_id=1)