# 🛡️ Face Recognition Attendance System

<img src="./ShowCase/work Flow diagram.png" alt="Alt Text" width="800" hight="500">

![Status](https://img.shields.io/badge/Status-Development-orange)
![Architecture](https://img.shields.io/badge/Architecture-Clean--Service--Oriented-blue)
![AI-Engine](https://img.shields.io/badge/AI-HOG--128D-green)


A professional-grade biometric attendance solution designed with **Clean Architecture** and an **Incremental SDLC Model**. The system automates employee check-ins using 128-dimensional facial feature extraction and enforces complex business rules such as grace periods, late logging, and check-in cooldowns (Add attendance log after a period of time).

---

## 🏗️ Project Architecture
The system follows a **Separation of Concerns** principle to ensure high maintainability and testability for SQA workflows.



* **API Layer (Routers):** Handles HTTP requests/responses and Swagger documentation.
* **Service Layer (The Brain):** Contains logic for Enrollment, Attendance rules, and Shift management.
* **AI Detection Service:** A technical service for decoding images and matching faces via HOG models.
* **Data Access Layer:** PostgreSQL via SQLAlchemy for relational data and facial embeddings.

---

## 🚀 Incremental Roadmap
- [x] **Increment 1:** Core AI Logic & FastAPI Integration
- [x] **Increment 2:** Database Schema & PostgreSQL Persistence
- [x] **Increment 3:** Service-Oriented Refactoring & Clean Architecture (Current)
- [ ] **Increment 4:** Frontend Dashboard & Real-time RTSP Monitoring

---

## 🛠️ Tech Stack
* **Backend:** FastAPI (Python 3.12)
* **Database:** PostgreSQL 15 (Dockerized)
* **AI/CV:** OpenCV, Dlib, face_recognition
* **ORM:** SQLAlchemy 2.0
* **OS:** Ubuntu 24.04.4 LTS
* **DevOps:** Docker & Docker-Compose

---

## 📂 Directory Structure
```text
📦 sentinel-ai-attendance
├── 📂 backend                  # FastAPI Application Root
│   ├── 📂 app                  # Core Application Logic
│   │   ├── 📂 api              # API Routing Layer
│   │   │   └── 📂 endpoints
│   │   │       ├──  detection.py      # Face detection & logging API
│   │   │       ├──  employees.py      # Employee CRUD operations
│   │   │       ├──  attendance.py     # Attendance & CSV reporting API
│   │   │       └──  shifts.py         # Shift configuration API
│   │   │
│   │   ├── 📂 core             # System Configuration
│   │   │   ├──  config.py         # Environment variables
│   │   │   └──  database.py       # SQLAlchemy setup & DB session
│   │   │
│   │   ├── 📂 models           # SQLAlchemy Database Models
│   │   │   ├──  employee.py       # Employee schema (w/ Department)
│   │   │   ├──  attendance.py     # Timezone-aware Attendance logs
│   │   │   └──  shift.py          # Shift timing & grace periods
│   │   │
│   │   ├── 📂 schemas          # Pydantic Validation Schemas
│   │   │   ├──  faceSchemas.py        # Detection, ShiftInfo, Metadata models
│   │   │   ├──  employeeSchemas.py    # Employee validation
│   │   │   └──  attendanceShcemas.py  # Log and Report validation
│   │   │
│   │   ├── 📂 services         # Business & AI Logic (The "Brain")
│   │   │   ├── ai_service.py     # Face encoding & distance math
│   │   │   ├── detect.py         # Frame analysis & match logic
│   │   │   └── attendance.py     # Late checks, cooldowns, CSV export
│   │   │
│   │   └──  main.py          # FastAPI application entry point
│   │
│   ├──  Dockerfile           # Backend container instructions
│   └──  requirements.txt     # Python dependencies (FastAPI, OpenCV, Pandas)
│
├──  Test                     # all test Scripts and Test Data ( Review code before use Test scripts) 
├──  docker-compose.yml       # Multi-container orchestration (DB + API)
├──  .env                     # Environment variables (DB credentials, TZ)
└──  README.md                # Project documentation
```

## Launch Infrastructure
```bash
docker-compose up --build 
```
## access api docs
```bash
http://localhost:8011/docs
```

### Face Detection demonstration
#### Ligh mode
<img src="./ShowCase/light.gif" alt="Alt Text" width="800" hight="400">

### Dark mode
I take the camera feed from IP camera in The Dark.. it is working perfectly.
<br>
<img src="./ShowCase/dark.gif" alt="Alt Text" width="800" hight="400">