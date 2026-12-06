```markdown
<div align="center">

# 🛡️ ElderLife AI — Autonomous Elderly Safety & Care Orchestration Agent

**Multi-Modal Fall Detection, Behavioral Anomaly Telemetry & Autonomous Escalation Platform**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18%2B-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://reactjs.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-TCN_Temporal-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org)
[![Docker](https://img.shields.io/badge/Docker-Compose_Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![Bilingual](https://img.shields.io/badge/i18n-EN_%7C_AR_(RTL)-success?style=for-the-badge)]()

*Enterprise-grade multi-modal AI ecosystem combining real-time Computer Vision pose estimation, wearable inertial telemetry (SisFall/UniMiB), smart-home ambient behavioral modeling (CASAS), and an autonomous risk-escalation engine.*

[Architecture](#-system-architecture) • [Core Capabilities](#-core-engineering-capabilities) • [Repository Structure](#-repository-architecture) • [Quick Start](#-quick-start--deployment) • [AI & ML Benchmarks](#-multi-modal-ai--ml-benchmarks)

</div>

---

## 🎯 Executive Summary & Problem Space

Elderly care systems traditionally suffer from **single-modality brittleness** (high false-alarm rates from standalone accelerometers or blind spots in camera-only setups) and **passive alerting** (dumping raw notifications without contextual risk orchestration).

**ElderLife AI** solves this by architecting an end-to-end **Autonomous Safety Agent** that fuses heterogeneous telemetry streams—**Vision Pose Sequences**, **Wearable Inertial Sensors**, and **Ambient Smart-Home Activity**—into a unified risk scoring and autonomous decision engine, complete with bilingual (English/Arabic RTL) caregiver dashboards and executive Power BI analytics[cite: 2].

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Edge_Ingestion ["1. Multi-Modal Telemetry Ingestion"]
        CAM["🎥 Video / Edge Camera\n(MediaPipe Pose Landmarker)"]
        IMU["⌚ Wearable Accelerometer\n(SisFall / UniMiB Streams)"]
        IOT["🏠 Smart Home Sensors\n(CASAS Ambient Logs)"]
    end

    subgraph Inference_Layer ["2. ML & Temporal Deep Learning Layer"]
        TCN["🧠 PyTorch Temporal ConvNet\n(fall_tcn.pt - Sequence Modeling)"]
        ET["🌲 ExtraTrees / Ensemble Classifiers\n(unimib_fall & accel_fall.joblib)"]
        RISK["⚖️ Composite Risk & Anomaly Engine\n(risk_service.py & risk_model.json)"]
    end

    subgraph Autonomous_Core ["3. Backend & Autonomous Agent Core (FastAPI)"]
        AGENT["🤖 Autonomous Decision Engine\n(decision.py & service.py)"]
        SCHED["💊 Medication & Care Scheduler\n(Alembic / SQLAlchemy DB)"]
        THROT["🛡️ Alert Throttling & Escalation\n(notifications.py & throttle.py)"]
    end

    subgraph Presentation ["4. Client & Executive Analytics Layer"]
        WEB["💻 Bilingual Web Portal (EN/AR)\n(React + Vite Dashboard)"]
        PBI["📊 Executive Care Analytics\n(Power BI DAX & Power Query)"]
    end

    CAM --> TCN
    IMU --> ET
    IOT --> RISK
    TCN --> RISK
    ET --> RISK
    RISK --> AGENT
    SCHED --> AGENT
    AGENT --> THROT
    THROT --> WEB
    SCHED --> PBI
    RISK --> PBI

```

---

## 🚀 Core Engineering Capabilities

### 1. Multi-Modal Fall & Anomaly Detection

* **Spatio-Temporal Vision Pipeline (`fall_detection/` & `computer_vision/`):** Extracts 33-point skeletal keypoints via MediaPipe (`pose_landmarker_lite.task`), engineers kinematic velocity/angle features, and runs sequence inference using a custom **PyTorch Temporal Convolutional Network (`fall_tcn.pt`)** benchmarked against Random Forest, Logistic Regression, and Rule-Based baselines.


* **Inertial Wearable Telemetry (`ml/` & `backend/app/`):** Processes tri-axial accelerometer windows trained on real-world **SisFall** and **UniMiB SHAR** datasets (`unimib_fall_extratrees.joblib`, `real_sisfall_fall.joblib`) to detect sudden impact and post-fall immobility.


* **Ambient Smart-Home Behavioral Modeling:** Evaluates daily living routines (ADL) using **CASAS** smart-home telemetry to detect subtle deviations, prolonged inactivity, or wandering anomalies before critical incidents occur.



### 2. Autonomous Decision & Escalation Engine (`ElderLife_AI_Agent_MVP/`)

* **Context-Aware Triage (`decision.py`):** Evaluates incident severity by cross-referencing immediate fall probabilities with longitudinal patient risk profiles, medication adherence status, and time-of-day context.


* **Intelligent Alert Throttling (`throttle.py`):** Prevents caregiver alarm fatigue via stateful deduplication, cooldown windows, and progressive escalation tiers (Caregiver → Emergency Contact → Medical Dispatch).



### 3. Clinical & Care Operations Backend (`backend/`)

* **Production REST API:** Built on **FastAPI** with modular routers (`alerts`, `analytics`, `auth_admin`, `careplan`, `dashboard`, `elder_self`, `elderly`, `events`, `medications`, `sensors`, `demo`).


* **Database & Schema Governance:** Managed via **SQLAlchemy** and **Alembic** versioned migrations (`0001_baseline.py`, `0002_medication_schedules.py`), supporting both zero-config SQLite (`elderlife4.db`) and production PostgreSQL.


* **Automated Medication Scheduler:** Background worker (`medication_scheduler.py`) tracking dosage schedules, missed-dose alerts, and compliance metrics.



### 4. Bilingual Caregiver UI & Executive BI (`frontend/` & `power_bi/`)

* **Full EN/AR Localization (`i18n`):** Native right-to-left (RTL) Arabic and English interfaces across both backend API responses (`backend/app/i18n.py`) and the React/Vite frontend (`ar.js`, `en.js`).


* **Self-Check-In Portal:** Dedicated simplified interface (`elder_self.py`) enabling seniors to log daily wellness check-ins and confirm medication intake.


* **Power BI Clinical Suite:** Turnkey ETL pipeline (`power_query.m`), semantic data dictionary, and clinical KPIs (`measures.dax`) for longitudinal risk auditing.



---

## 📂 Repository Architecture

```text
ElderLife-AI-Autonomous-Elderly-Safety-Agent/
├── backend/                        # FastAPI Core Application & REST Endpoints
│   ├── alembic/                    # Database schema migrations
│   ├── app/
│   │   ├── api/                    # Modular REST routers (alerts, meds, sensors, dashboard, etc.)
│   │   ├── core/                   # Security, logging, and environment configurations
│   │   ├── db/                     # SQLAlchemy ORM models & database sessions
│   │   ├── models/                 # Serialized production ML artifacts (.joblib, .json)
│   │   ├── services/               # Risk engine, alert throttling, medication scheduler
│   │   └── i18n.py                 # Server-side bilingual localization engine
│   └── tests/                      # Unit & integration test suite
├── ElderLife_AI_Agent_MVP/         # Autonomous Decision & Triage Agent Module
│   └── backend/app/agent/          # Core decision logic (decision.py, service.py, INTEGRATION.md)
├── fall_detection/                 # End-to-End Computer Vision & Temporal DL Pipeline
│   ├── configs/                    # Hyperparameters & pipeline YAML configurations
│   ├── models/                     # PyTorch Temporal ConvNet (fall_tcn.pt) & Pose Landmarker
│   ├── reports/                    # Ablation studies, confusion matrices & HTML showcase
│   ├── scripts/                    # Training, feature extraction & demo inference scripts
│   └── src/                        # Pose/motion feature extractors & inference service
├── computer_vision/                # Real-Time Camera Stream Monitor & Edge Pipeline
├── ml/                             # Multi-Modal ML Research, Training & Evaluation Suite
│   ├── data/                       # SisFall, CASAS & synthetic telemetry generators
│   ├── preprocessing/              # Signal windowing & feature extraction pipelines
│   ├── training/                   # Model training (SisFall, CASAS, Pose, Risk, Anomaly)
│   └── reports/                    # ROC/PR curves, confusion matrices & evaluation metrics
├── frontend/                       # React + Vite Bilingual Caregiver & Elder Dashboard
├── power_bi/                       # DAX measures, Power Query M scripts & BI schemas
├── database/                       # Raw SQL DDL schemas & ERD documentation
├── scripts/                        # Windows PowerShell automation & validation scripts
├── docs/                           # Architecture specs, API contracts, Model Cards & EDA
├── Start-ElderLife.bat             # One-click full-stack Windows launcher
├── Stop-ElderLife.bat              # Graceful service teardown script
├── Demo-Fall-Video.bat             # Live computer-vision fall detection demo runner
└── docker-compose.yml              # Multi-container orchestration (Backend + Frontend)

```

---

## ⚡ Quick Start & Deployment

### Option A: One-Click Windows Execution (Recommended for Local Demo)

The repository includes automated orchestration scripts for instant setup and demonstration on Windows:

1. **Launch Full Stack (Backend + Frontend):**
```bat
Start-ElderLife.bat

```


2. **Run Live Computer Vision Fall Detection Demo (using `fall_demo.mp4`):**
```bat
Demo-Fall-Video.bat

```


3. **Stop All Services:**
```bat
Stop-ElderLife.bat

```



### Option B: Docker Compose (Production / Cross-Platform)

```bash
cp .env.example .env
docker-compose up --build -d

```

* **Frontend Dashboard:** `http://localhost:5173` (or configured container port)
* **Backend API & Swagger Docs:** `http://localhost:8000/docs`

### Option C: Manual Developer Setup

```bash
# 1. Backend Setup
cd backend
pip install -r requirements.txt -r requirements-ml.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000

# 2. Frontend Setup
cd ../frontend
npm install
npm run dev

```

---

## 🧠 Multi-Modal AI & ML Benchmarks

All models are backed by reproducible training pipelines (`ml/training/` & `fall_detection/scripts/`), ablation studies, and automated evaluation reports located in `docs/MODEL_EVALUATION.md` and `fall_detection/reports/showcase.html`:

| Modality | Model Architecture | Dataset / Domain | Artifact |
| --- | --- | --- | --- |
| **Computer Vision** | Temporal Convolutional Network (TCN) | URFD / Pose Sequences (33 Landmarks) | `fall_detection/models/fall_tcn.pt` |
| **Wearable IMU** | ExtraTrees Ensemble Classifier | UniMiB SHAR & SisFall Accelerometry | `unimib_fall_extratrees.joblib` |
| **Activity Recognition** | Gradient Boosted / RF Classifier | SisFall ADL vs. Fall Windows | `real_sisfall_activity.joblib` |
| **Ambient Smart Home** | Behavioral Baseline & Anomaly Detector | CASAS Smart-Home Sensor Logs | `ml/training/casas_baselines.py` |
| **Clinical Risk** | Multi-Factor Weighted Risk Scorer | Longitudinal Vitals, Meds & Alerts | `backend/app/models/risk_model.json` |

---

## 🧪 Verification & Quality Assurance

The codebase enforces strict engineering reliability through multi-layer automated test suites across every subsystem:

```bash
# Run Master Validation Suite
python tests/run_all.py

# Run Individual Subsystem Tests
pytest backend/tests/
pytest fall_detection/tests/
pytest ml/tests/
pytest computer_vision/tests/
node frontend/tests/run.mjs

```

---

## 📚 Technical Documentation Index

* **System Architecture & Design:** `docs/ARCHITECTURE.md` | `docs/SYSTEM_DESIGN.md`
* **API Reference & Contracts:** `docs/API_DOCUMENTATION.md` | `fall_detection/docs/api-contract.md`
* **Database Schema & ERD:** `docs/DATABASE_ERD.md` | `data_preparation_and_db/ERD - photo.png`
* **ML Governance & Model Cards:** `fall_detection/docs/model-card.md` | `docs/MODEL_EVALUATION.md` | `docs/FEATURE_ENGINEERING.md`
* **Business Intelligence Guide:** `docs/POWER_BI_GUIDE.md` | `power_bi/dashboard_spec.md`



```

```
