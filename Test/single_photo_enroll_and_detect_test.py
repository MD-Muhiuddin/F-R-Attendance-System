import requests
import base64
import os
import argparse
import sys
import json

# --- Configuration ---
BASE_URL = "http://localhost:8011/api/v1"
ENROLL_URL = f"{BASE_URL}/enrollment/enroll"
DETECT_URL = f"{BASE_URL}/detection/detect"

def get_base64_image(image_path):
    """Utility to convert image file to base64 string."""
    # Clean up the path in case of accidental spaces or quotes
    image_path = image_path.strip().strip("'").strip('"')
    if not os.path.exists(image_path):
        print(f"Error: File '{image_path}' not found.")
        return None
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

def enroll_employee(name, image_path, shift_id):
    img_str = get_base64_image(image_path)
    if not img_str: return

    payload = {"full_name": name, "image": img_str, "shift_id": shift_id}
    try:
        response = requests.post(ENROLL_URL, json=payload)
        print(f"\nHTTP Status: {response.status_code}")
        print(json.dumps(response.json(), indent=4))
    except Exception as e:
        print(f"Connection Error: {e}")

def test_detection(image_path):
    img_str = get_base64_image(image_path)
    if not img_str: return

    payload = {"image": img_str}
    try:
        response = requests.post(DETECT_URL, json=payload)
        print(f"\nHTTP Status: {response.status_code}")
        print(json.dumps(response.json(), indent=4))
    except Exception as e:
        print(f"Connection Error: {e}")

def interactive_mode():
    """Asks the user what they want to do step-by-step."""
    print("\n--- Easy API Tester ---")
    print("1. Enroll a New Employee")
    print("2. Detect/Identify from Image")
    choice = input("Select an option (1 or 2): ").strip()

    if choice == "1":
        name = input("Enter Full Name: ")
        path = input("Drag and drop image here (or type path): ")
        sid = input("Enter Shift ID (number): ")
        enroll_employee(name, path, int(sid))
    elif choice == "2":
        path = input("Drag and drop image here (or type path): ")
        test_detection(path)
    else:
        print("Invalid selection.")

if __name__ == "__main__":
    # If no arguments are passed, go to interactive mode
    if len(sys.argv) == 1:
        interactive_mode()
    else:
        # Keep original argparse functionality for power users
        parser = argparse.ArgumentParser(description="Raw API Tester")
        subparsers = parser.add_subparsers(dest="command")

        enroll_parser = subparsers.add_parser("enroll")
        enroll_parser.add_argument("name")
        enroll_parser.add_argument("image")
        enroll_parser.add_argument("shift_id", type=int)

        detect_parser = subparsers.add_parser("detect")
        detect_parser.add_argument("image")

        args = parser.parse_args()

        if args.command == "enroll":
            enroll_employee(args.name, args.image, args.shift_id)
        elif args.command == "detect":
            test_detection(args.image)