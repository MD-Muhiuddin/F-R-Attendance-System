import requests
import base64
import os
import json
import argparse

# --- Configuration ---
BASE_URL = "http://localhost:8011/api/v1"
def get_base64_image(image_path):
    """Utility to convert image file to base64 string."""
    if not os.path.exists(image_path):
        print(f"❌ Error: File '{image_path}' not found.")
        return None
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

def run_batch_process(folder_path, shift_id):
    """
    Enrolls every image in a folder and then fetches the full employee list.
    """
    enroll_url = f"{BASE_URL}/enrollment/enroll"
    list_url = f"{BASE_URL}/employees/employees"
    
    # 1. Validation
    if not os.path.exists(folder_path):
        print(f"❌ Error: Folder '{folder_path}' not found.")
        return

    valid_extensions = ('.jpg', '.jpeg', '.png')
    image_files = [f for f in os.listdir(folder_path) if f.lower().endswith(valid_extensions)]

    if not image_files:
        print(f"⚠️ No images found in '{folder_path}'.")
        return

    print(f"🚀 Starting Batch Enrollment into Shift ID: {shift_id}")
    print("-" * 60)

    # 2. Sequential Enrollment
    for filename in image_files:
        employee_name = os.path.splitext(filename)[0]
        image_path = os.path.join(folder_path, filename)
        img_str = get_base64_image(image_path)
        
        if not img_str: continue

        payload = {
            "full_name": employee_name,
            "image": img_str,
            "shift_id": shift_id
        }

        try:
            response = requests.post(enroll_url, json=payload)
            if response.status_code == 200:
                print(f"✅ Enrolled: {employee_name:<20} | ID: {response.json().get('employee_id')}")
            else:
                print(f"❌ Failed:   {employee_name:<20} | Reason: {response.json().get('detail')}")
        except Exception as e:
            print(f"⚠️ Connection Error for {filename}: {e}")

    # 3. Final Verification: Get All Employees
    print("\n" + "="*25 + " FINAL EMPLOYEE LIST " + "="*25)
    try:
        res = requests.get(list_url)
        if res.status_code == 200:
            employees = res.json()
            # Table Header
            print(f"{'DB ID':<6} | {'EMPLOYEE ID':<15} | {'FULL NAME':<20} | {'SHIFT'}")
            print("-" * 71)
            for emp in employees:
                # Based on our EmployeeOut schema
                print(f"{emp.get('id'):<6} | {emp.get('employee_id'):<15} | {emp.get('full_name'):<20} | ID: {emp.get('shift_id')}")
            print(f"\nTotal Employees in Database: {len(employees)}")
        else:
            print(f"❌ Could not retrieve list: {res.text}")
    except Exception as e:
        print(f"⚠️ Error fetching list: {e}")
    print("="*71)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch Enroll and Verify")
    parser.add_argument("--folder", required=True, help="Folder containing employee photos")
    parser.add_argument("--shift", type=int, required=True, help="Shift ID to assign to these employees")
    
    args = parser.parse_args()
    run_batch_process(args.folder, args.shift)


#python batch_enroll.py --folder ./testData --shift 1