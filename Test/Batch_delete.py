import requests
import base64
import os
import json
import argparse
import time

# --- CONFIGURATION ---
DEFAULT_URL = "http://localhost:8011/api/v1"

def encode_image(image_path):
    try:
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode('utf-8')
    except Exception as e:
        print(f"   ⚠️ Error reading file: {e}")
        return None

def delete_employee(emp_id, name, base_url):
    """Sends the DELETE request and prints the server's confirmation message."""
    url = f"{base_url}/employees/{emp_id}"
    try:
        print(f"   🔥 Deleting {name} (ID: {emp_id})...")
        response = requests.delete(url)
        
        if response.status_code == 200:
            data = response.json()
            server_msg = data.get("message", "Deleted")
            print(f"      ✅ SUCCESS: {server_msg}")
        elif response.status_code == 404:
            print(f"      ⚠️  Already deleted (404)")
        else:
            print(f"      ❌ Failed: {response.text}")
    except Exception as e:
        print(f"      ❌ Connection Error: {e}")

def process_image(filepath, base_url):
    """Detects faces in an image and triggers deletion for matches."""
    filename = os.path.basename(filepath)
    print(f"\n📦 Processing Image: {filename}")
    print("-" * 50)

    detect_url = f"{base_url}/detection/detect"
    img_b64 = encode_image(filepath)
    if not img_b64: return

    try:
        res = requests.post(detect_url, json={"image": img_b64})
        if res.status_code != 200:
            print(f"   ❌ Detection API Failed: {res.text}")
            return

        data = res.json()
        detections = data.get("detections", [])
        
        if not detections:
            print("   👀 No faces found in this image.")
            return

        for face in detections:
            name = face.get("full_name")
            emp_id = face.get("employee_id")
            # Ensure your backend includes these keys in the detection response
            if emp_id and name != "Unknown":
                print(f"   🎯 MATCH FOUND: '{name}'")
                delete_employee(emp_id, name, base_url)
            else:
                print(f"   👻 Unknown Face - Ignoring.")

    except Exception as e:
        print(f"   ❌ Critical Error: {e}")

if __name__ == "__main__":
    # --- ARGUMENT PARSER ---
    parser = argparse.ArgumentParser(description="Batch Detect & Delete Tool")
    
    # This allows you to pass --folder from the terminal
    parser.add_argument("--folder", 
                        required=True, 
                        help="The folder name/path containing images for deletion")
    
    parser.add_argument("--url", 
                        default=DEFAULT_URL, 
                        help="Base API URL (default: http://localhost:8011/api/v1)")
    
    args = parser.parse_args()

    # 1. Validation
    if not os.path.exists(args.folder):
        print(f"❌ Error: Folder '{args.folder}' not found.")
        exit(1)

    valid_exts = ('.jpg', '.jpeg', '.png')
    files = [f for f in os.listdir(args.folder) if f.lower().endswith(valid_exts)]
    
    print(f"🚀 Found {len(files)} images in '{args.folder}'. Starting Search & Destroy...\n")

    # 2. Main Loop
    for filename in files:
        path = os.path.join(args.folder, filename)
        process_image(path, args.url)
        time.sleep(0.5) 

    print("\n✅ Batch Processing Complete.")




#python delete_script.py --folder testData