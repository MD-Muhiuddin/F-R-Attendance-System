# 🛡️ Sentinel AI - Face Recognition Attendance System

![Status](https://img.shields.io/badge/Status-Development-orange)
![Architecture](https://img.shields.io/badge/Architecture-Clean--Service--Oriented-blue)
![AI-Engine](https://img.shields.io/badge/AI-HOG--128D-green)


Sentinel AI is a professional-grade biometric attendance solution designed with **Clean Architecture** and an **Incremental SDLC Model**. The system automates employee check-ins using 128-dimensional facial feature extraction and enforces complex business rules such as grace periods, late logging, and check-in cooldowns.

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
* **Backend:** FastAPI (Python 3.10+)
* **Database:** PostgreSQL 15 (Dockerized)
* **AI/CV:** OpenCV, Dlib, face_recognition
* **ORM:** SQLAlchemy 2.0
* **OS:** Linux Mint 21.3 (Host Environment)
* **DevOps:** Docker & Docker-Compose

---

## 📂 Directory Structure
```text
app/
├── api/             # API Routers & Unified api_router.py
│   └── endpoints/   # Individual modules (shifts, attendance, etc.)
├── services/        # Business logic & AI Processing
├── models/          # SQLAlchemy Database Models
├── schemas/         # Pydantic Data Validation Schemas
├── core/            # Database engine & Core configuration
└── main.py          # Application entry point
└── main.py 

```

## Launch Infrastructure
```bash
docker-compose up --build 
```
## access api docs
```bash
http://localhost:8011/docs
```