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

**ElderLife AI** solves this by architecting an end-to-end **Autonomous Safety Agent** that fuses heterogeneous telemetry streams—**Vision Pose Sequences**, **Wearable Inertial Sensors**, and **Ambient Smart-Home Activity**—into a unified risk scoring and autonomous decision engine, complete with bilingual (English/Arabic RTL) caregiver dashboards and executive Power BI analytics.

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
