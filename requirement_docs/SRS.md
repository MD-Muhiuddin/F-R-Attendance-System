# Software Requirements Specification (SRS)

## 1. Introduction
This document outlines the functional and non-functional requirements for the Sentinel AI attendance system.

## 2. Functional Requirements
- **FR-1 (Face Detection):** System shall detect human faces from a 720p+ video stream.The system shall decode Base64 images, detect a single face, and store a 128-dimensional encoding mapped to a unique employee_id.
- **FR-2 (Recognition):** The system shall compare incoming frames against the Employee table using Euclidean distance (threshold < 0.6) to identify staff.
- **FR-3 (Logging):** The system shall automatically calculate "Late" status by comparing the current server time against the ShiftConfiguration.start_time plus a grace period.
- **FR-4 (Cooldown Logic):**
    The system shall prevent redundant logs for the same employee if the time since their last log is less than the cooldown_mins parameter.

- **FR-5 (Management):** Admins shall be able to enroll, view, and delete employee profiles.
The system shall provide RESTful endpoints to Create, Read, Update, and Delete employees, shifts, and attendance history.

## 3. Non-Functional Requirements
- **NFR1:**
 Performance (Latency): Face detection and matching must return a result within 1.5 seconds on the target  hardware.

- **NFR2:** Scalability: The modular Clean Architecture shall allow for independent scaling of services and database connections via pooling (size=10, max_overflow=20).

- **NFR3:** Data Integrity: The system shall utilize database transactions (db.commit, db.rollback) to ensure that partial or failed attendance logs do not corrupt the database state.

- **NFR4:** Security: Raw biometric encodings shall be stored as binary arrays and should not be exposed via public GET requests for security/privacy compliance.

- **NFR5:** Maintainability: The codebase must follow a tiered structure (API -> Services -> Models) with empty __init__.py files to ensure proper Python package discovery.

## 4. Technology Stack
- **AI Layer:** dlib, face_recognition, OpenCV.
- **Backend:** Python 3.10+, FastAPI.
- **Frontend:** JavaScript (ES6), Chart.js, HTML5/CSS3.
- **Database:** PostgreSQL 15.
- **DevOps:** Docker, Docker Compose.


## 5. System Architecture & Data Design
The system follows a Modular Monolith pattern optimized for containerization.

### Database Schema:
- Employee: Stores full_name, employee_id (Primary Key), and face_encoding.
- ShiftConfiguration: Stores start_time, end_time, grace_period_mins, and cooldown_mins.
- AttendanceLog: Stores timestamp, status, and a Foreign Key to Employee.