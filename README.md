<div align="center">

<h1>🛡️ ElderLife AI — Autonomous Elderly Safety & Care Orchestration Agent</h1>

<p><strong>Multi-Modal Fall Detection, Behavioral Anomaly Telemetry & Autonomous Escalation Platform</strong></p>

<p>
  <img src="[https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)" alt="Python" />
  <img src="[https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-0.110%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)" alt="FastAPI" />
  <img src="[https://img.shields.io/badge/React-18%2B-61DAFB?style=for-the-badge&logo=react&logoColor=black](https://img.shields.io/badge/React-18%2B-61DAFB?style=for-the-badge&logo=react&logoColor=black)" alt="React" />
  <img src="[https://img.shields.io/badge/PyTorch-TCN_Temporal-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white](https://img.shields.io/badge/PyTorch-TCN_Temporal-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)" alt="PyTorch" />
  <img src="[https://img.shields.io/badge/Docker-Compose_Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white](https://img.shields.io/badge/Docker-Compose_Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)" alt="Docker" />
  <img src="[https://img.shields.io/badge/i18n-EN_%7C_AR_(RTL)-success?style=for-the-badge](https://img.shields.io/badge/i18n-EN_%7C_AR_(RTL)-success?style=for-the-badge)" alt="Bilingual" />
</p>

<p><em>Enterprise-grade multi-modal AI ecosystem combining real-time Computer Vision pose estimation, wearable inertial telemetry (SisFall/UniMiB), smart-home ambient behavioral modeling (CASAS), and an autonomous risk-escalation engine.</em></p>

</div>

<hr />

<h2>🎯 Executive Summary & Problem Space</h2>

<p>Elderly care systems traditionally suffer from <strong>single-modality brittleness</strong> (high false-alarm rates from standalone accelerometers or blind spots in camera-only setups) and <strong>passive alerting</strong> (dumping raw notifications without contextual risk orchestration).</p>

<p><strong>ElderLife AI</strong> solves this by architecting an end-to-end <strong>Autonomous Safety Agent</strong> that fuses heterogeneous telemetry streams—<strong>Vision Pose Sequences</strong>, <strong>Wearable Inertial Sensors</strong>, and <strong>Ambient Smart-Home Activity</strong>—into a unified risk scoring and autonomous decision engine, complete with bilingual (English/Arabic RTL) caregiver dashboards and executive Power BI analytics.</p>

<hr />

<h2>🏗️ End-to-End System Architecture</h2>

<p>The platform operates across four decoupled architectural tiers to guarantee low-latency edge inference, stateful clinical orchestration, and zero-fatigue alerting:</p>

<table>
  <thead>
    <tr>
      <th>Layer</th>
      <th>Subsystem Components</th>
      <th>Engineering Responsibility</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Multi-Modal Telemetry Ingestion</strong></td>
      <td>Edge Video Stream, Wearable IMU (SisFall/UniMiB), Smart-Home Sensors (CASAS)</td>
      <td>Captures 33-point skeletal keypoints, tri-axial acceleration windows, and ambient room transitions in real time.</td>
    </tr>
    <tr>
      <td><strong>2. ML & Temporal Inference Layer</strong></td>
      <td>PyTorch TCN (<code>fall_tcn.pt</code>), ExtraTrees Ensemble (<code>unimib_fall_extratrees.joblib</code>), Composite Risk Scorer</td>
      <td>Executes spatio-temporal fall classification, activity recognition, and longitudinal anomaly scoring.</td>
    </tr>
    <tr>
      <td><strong>3. Autonomous Agent & Backend Core</strong></td>
      <td>FastAPI REST Core, Autonomous Decision Engine (<code>decision.py</code>), Alert Throttler (<code>throttle.py</code>), Medication Scheduler</td>
      <td>Cross-references fall probabilities with patient clinical profiles, suppresses duplicate alarms, and triggers progressive escalation.</td>
    </tr>
    <tr>
      <td><strong>4. Presentation & Executive BI</strong></td>
      <td>React + Vite Bilingual Portal (EN/AR RTL), Self-Check-In Interface, Power BI Suite (DAX & Power Query)</td>
      <td>Delivers real-time caregiver alerts, senior medication check-ins, and longitudinal clinical KPI dashboards.</td>
    </tr>
  </tbody>
</table>

<hr />

<h2>🚀 Core Engineering Capabilities</h2>

<h3>1. Multi-Modal Fall & Anomaly Detection</h3>
<ul>
  <li><strong>Spatio-Temporal Vision Pipeline (<code>fall_detection/</code> & <code>computer_vision/</code>):</strong> Extracts 33-point skeletal keypoints via MediaPipe (<code>pose_landmarker_lite.task</code>), engineers kinematic velocity and joint-angle features, and runs sequence inference using a custom <strong>PyTorch Temporal Convolutional Network (<code>fall_tcn.pt</code>)</strong> benchmarked against Random Forest, Logistic Regression, and Rule-Based baselines.</li>
  <li><strong>Inertial Wearable Telemetry (<code>ml/</code> & <code>backend/app/</code>):</strong> Processes tri-axial accelerometer windows trained on real-world <strong>SisFall</strong> and <strong>UniMiB SHAR</strong> datasets (<code>unimib_fall_extratrees.joblib</code>, <code>real_sisfall_fall.joblib</code>) to detect sudden impact and post-fall immobility.</li>
  <li><strong>Ambient Smart-Home Behavioral Modeling:</strong> Evaluates daily living routines (ADL) using <strong>CASAS</strong> smart-home telemetry to detect subtle deviations, prolonged inactivity, or wandering anomalies before critical incidents occur.</li>
</ul>

<h3>2. Autonomous Decision & Escalation Engine (<code>ElderLife_AI_Agent_MVP/</code>)</h3>
<ul>
  <li><strong>Context-Aware Triage (<code>decision.py</code>):</strong> Evaluates incident severity by cross-referencing immediate fall probabilities with longitudinal patient risk profiles, medication adherence status, and time-of-day context.</li>
  <li><strong>Intelligent Alert Throttling (<code>throttle.py</code>):</strong> Prevents caregiver alarm fatigue via stateful deduplication, cooldown windows, and progressive escalation tiers (Caregiver → Emergency Contact → Medical Dispatch).</li>
</ul>

<h3>3. Clinical & Care Operations Backend (<code>backend/</code>)</h3>
<ul>
  <li><strong>Production REST API:</strong> Built on <strong>FastAPI</strong> with modular routers (<code>alerts</code>, <code>analytics</code>, <code>auth_admin</code>, <code>careplan</code>, <code>dashboard</code>, <code>elder_self</code>, <code>elderly</code>, <code>events</code>, <code>medications</code>, <code>sensors</code>, <code>demo</code>).</li>
  <li><strong>Database & Schema Governance:</strong> Managed via <strong>SQLAlchemy</strong> and <strong>Alembic</strong> versioned migrations (<code>0001_baseline.py</code>, <code>0002_medication_schedules.py</code>), supporting both zero-config SQLite (<code>elderlife4.db</code>) and production PostgreSQL.</li>
  <li><strong>Automated Medication Scheduler:</strong> Background worker (<code>medication_scheduler.py</code>) tracking dosage schedules, missed-dose alerts, and compliance metrics.</li>
</ul>

<h3>4. Bilingual Caregiver UI & Executive BI (<code>frontend/</code> & <code>power_bi/</code>)</h3>
<ul>
  <li><strong>Full EN/AR Localization (<code>i18n</code>):</strong> Native right-to-left (RTL) Arabic and English interfaces across both backend API responses (<code>backend/app/i18n.py</code>) and the React/Vite frontend (<code>ar.js</code>, <code>en.js</code>).</li>
  <li><strong>Self-Check-In Portal:</strong> Dedicated simplified interface (<code>elder_self.py</code>) enabling seniors to log daily wellness check-ins and confirm medication intake.</li>
  <li><strong>Power BI Clinical Suite:</strong> Turnkey ETL pipeline (<code>power_query.m</code>), semantic data dictionary, and clinical KPIs (<code>measures.dax</code>) for longitudinal risk auditing.</li>
</ul>

<hr />

<h2>📂 Repository Architecture</h2>

<pre>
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
</pre>

<hr />

<h2>⚡ Quick Start & Deployment</h2>

<h3>Option A: One-Click Windows Execution (Recommended for Local Demo)</h3>
<p>The repository includes automated orchestration scripts for instant setup and demonstration on Windows:</p>
<ol>
  <li><strong>Launch Full Stack (Backend + Frontend):</strong> Run <code>Start-ElderLife.bat</code></li>
  <li><strong>Run Live Computer Vision Fall Detection Demo (using <code>fall_demo.mp4</code>):</strong> Run <code>Demo-Fall-Video.bat</code></li>
  <li><strong>Stop All Services:</strong> Run <code>Stop-ElderLife.bat</code></li>
</ol>

<h3>Option B: Docker Compose (Production / Cross-Platform)</h3>
<pre>
cp .env.example .env
docker-compose up --build -d
</pre>
<ul>
  <li><strong>Frontend Dashboard:</strong> <code>http://localhost:5173</code></li>
  <li><strong>Backend API & Swagger Docs:</strong> <code>http://localhost:8000/docs</code></li>
</ul>

<h3>Option C: Manual Developer Setup</h3>
<pre>
# 1. Backend Setup
cd backend
pip install -r requirements.txt -r requirements-ml.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000

# 2. Frontend Setup
cd ../frontend
npm install
npm run dev
</pre>

<hr />

<h2>🧠 Multi-Modal AI & ML Benchmarks</h2>

<p>All models are backed by reproducible training pipelines (<code>ml/training/</code> & <code>fall_detection/scripts/</code>), ablation studies, and automated evaluation reports located in <code>docs/MODEL_EVALUATION.md</code> and <code>fall_detection/reports/showcase.html</code>:</p>

<table>
  <thead>
    <tr>
      <th>Modality</th>
      <th>Model Architecture</th>
      <th>Dataset / Domain</th>
      <th>Artifact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Computer Vision</strong></td>
      <td>Temporal Convolutional Network (TCN)</td>
      <td>URFD / Pose Sequences (33 Landmarks)</td>
      <td><code>fall_detection/models/fall_tcn.pt</code></td>
    </tr>
    <tr>
      <td><strong>Wearable IMU</strong></td>
      <td>ExtraTrees Ensemble Classifier</td>
      <td>UniMiB SHAR & SisFall Accelerometry</td>
      <td><code>unimib_fall_extratrees.joblib</code></td>
    </tr>
    <tr>
      <td><strong>Activity Recognition</strong></td>
      <td>Gradient Boosted / RF Classifier</td>
      <td>SisFall ADL vs. Fall Windows</td>
      <td><code>real_sisfall_activity.joblib</code></td>
    </tr>
    <tr>
      <td><strong>Ambient Smart Home</strong></td>
      <td>Behavioral Baseline & Anomaly Detector</td>
      <td>CASAS Smart-Home Sensor Logs</td>
      <td><code>ml/training/casas_baselines.py</code></td>
    </tr>
    <tr>
      <td><strong>Clinical Risk</strong></td>
      <td>Multi-Factor Weighted Risk Scorer</td>
      <td>Longitudinal Vitals, Meds & Alerts</td>
      <td><code>backend/app/models/risk_model.json</code></td>
    </tr>
  </tbody>
</table>

<hr />

<h2>🧪 Verification & Quality Assurance</h2>

<p>The codebase enforces strict engineering reliability through multi-layer automated test suites across every subsystem:</p>

<pre>
# Run Master Validation Suite
python tests/run_all.py

# Run Individual Subsystem Tests
pytest backend/tests/
pytest fall_detection/tests/
pytest ml/tests/
pytest computer_vision/tests/
node frontend/tests/run.mjs
</pre>

<hr />

<h2>📚 Technical Documentation Index</h2>

<ul>
  <li><strong>System Architecture & Design:</strong> <code>docs/ARCHITECTURE.md</code> | <code>docs/SYSTEM_DESIGN.md</code></li>
  <li><strong>API Reference & Contracts:</strong> <code>docs/API_DOCUMENTATION.md</code> | <code>fall_detection/docs/api-contract.md</code></li>
  <li><strong>Database Schema & ERD:</strong> <code>docs/DATABASE_ERD.md</code> | <code>data_preparation_and_db/ERD - photo.png</code></li>
  <li><strong>ML Governance & Model Cards:</strong> <code>fall_detection/docs/model-card.md</code> | <code>docs/MODEL_EVALUATION.md</code> | <code>docs/FEATURE_ENGINEERING.md</code></li>
  <li><strong>Business Intelligence Guide:</strong> <code>docs/POWER_BI_GUIDE.md</code> | <code>power_bi/dashboard_spec.md</code></li>
</ul>
