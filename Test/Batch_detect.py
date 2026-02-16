import requests
import base64
import os
import sys
import json

# --- CONFIGURATION ---
API_URL = "http://localhost:8011/api/v1/detection/detect"
FOLDER_PATH = "testData/enroll_data"  
VALID_EXTENSIONS = (".jpg", ".jpeg", ".png")

def batch_detect_attendance():
    if not os.path.exists(FOLDER_PATH):
        print(f"❌ Error: Folder '{FOLDER_PATH}' not found.")
        sys.exit(1)

    print(f"📂 Batch Attendance Scan: {FOLDER_PATH}\n")
    
    # Updated Header to focus on Attendance Status and Server Time
    header = f"{'FILE NAME':<18} | {'NAME':<15} | {'STATUS':<30} | {'TIME'}"
    print(header)
    print("-" * len(header))

    files = [f for f in os.listdir(FOLDER_PATH) if f.lower().endswith(VALID_EXTENSIONS)]
    
    if not files:
        print("⚠️ No image files found.")
        return

    for filename in files:
        file_path = os.path.join(FOLDER_PATH, filename)
        
        try:
            with open(file_path, "rb") as f:
                img_str = base64.b64encode(f.read()).decode('utf-8')

            # Send to API
            response = requests.post(API_URL, json={"image": img_str})
            
            if response.status_code == 200:
                data = response.json()
                detections = data.get("detections", [])
                
                if not detections:
                    print(f"{filename:<18} | {'-':<15} | {'No Face Detected':<30} | -")
                    continue

                for det in detections:
                    # Extracting the Increment 4 specific fields
                    name = det.get('full_name', 'Unknown')
                    status = det.get('log_status', 'N/A')
                    s_time = det.get('server_time', 'N/A')
                    
                    print(f"{filename:<18} | {name:<15} | {status:<30} | {s_time}")
            else:
                print(f"{filename:<18} | ❌ ERROR  | {response.status_code:<30} | -")

        except Exception as e:
            print(f"{filename:<18} | ❌ CRASH  | {str(e)[:28]:<30} | -")

    print("-" * len(header))
    print("✅ Batch Attendance Processing Complete.")

if __name__ == "__main__":
    batch_detect_attendance()

 
#python script.py --folder ./my_custom_folder.