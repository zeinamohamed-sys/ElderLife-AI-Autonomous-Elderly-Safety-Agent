# ElderLife AI — delivery status (26 Nov 2026)

## What this package is

This is the **application source package** intended to be completed and validated locally before a later website conversion. It includes the FastAPI backend, React frontend, database models/migrations, ML/CV pipelines, demo data, Power BI source assets, tests, and Windows/Docker setup scripts. It is not a hosted website or a verified production deployment.

## Real SisFall update (26 Nov 2026)

The supplied SisFall archive has now been processed and used for a real-data training run. See `docs/REAL_SISFALL_RUN_2026-11-26.md` and `ml/reports/real_sisfall_fall_metrics.json` for the protocol, held-out metrics, and limitations. The trained model was exported to `backend/app/models/accel_fall.joblib`. This is still a controlled simulated-fall dataset result, not live-resident validation.

## Verification performed for this handoff

Command: `python tests/run_all.py`

| Suite | Result |
|---|---:|
| Backend unit/structure/dashboard/accelerometer/API tests | 58 passed |
| ML pipeline tests | 17 passed |
| Main computer-vision pipeline tests | 7 passed |
| Power BI asset checks | 5 passed |
| Python static-name check | 1 passed |
| **Total** | **88 passed** |

Frontend tests and production build were **not run**: `frontend/node_modules` is absent and dependency installation previously timed out. The passing Python tests include generated/synthetic inputs; they do not establish real-world fall-detection accuracy or an end-to-end live-camera deployment.

## Remaining items that cannot honestly be marked complete here

1. **Additional real-data work:** SisFall preprocessing, EDA, fall-model training, and export have now been run; see the report above. CASAS and team fall-image real-data training remain pending. Keep SisFall results clearly labelled as a held-out simulated-fall benchmark, not real-world accuracy.
2. **Frontend build/browser test:** run `npm ci`, `npm test`, and `npm run build` in `frontend/` on a machine with working package access; then test against the backend.
3. **Windows/Docker/PostgreSQL end-to-end:** create `.env` from `.env.example`, set unique secrets, start the stack, and verify health/API and database persistence.
4. **Live webcam:** test on the target laptop with the camera and local MediaPipe/OpenCV dependencies; verify an event reaches the backend and escalation works.
5. **Power BI:** the source assets and CSV samples are present; a real `.pbix` must be created and saved in Power BI Desktop.
6. **Website conversion:** intentionally deferred until the application is validated. The current React app and API are the source product to convert/deploy later.

## Next local validation sequence

```powershell
# From the project root
python tests/run_all.py

cd frontend
npm ci
npm test
npm run build
cd ..

# After creating and securing .env
 docker compose config
 docker compose up --build
```

Do not describe the project as production-ready until the local frontend build, database-backed workflow, real-data evaluation, and physical camera test are completed. Do not claim medical diagnosis or emergency-service integration; the current product records reminders and escalates caregiver alerts.


## UniMiB-SHAR add-on (27 Nov 2026)

Added an isolated UniMiB-SHAR ExtraTrees artifact and API routes `/sensor/unimib/model` and `/sensor/unimib`. This model accepts 151x3 windows and is deliberately separate from the SisFall 150x3/50 Hz endpoint. Label mapping is 1=ADL, 2=Fall; threshold is 0.5. Its reported metrics come from one subject-grouped holdout only; it is not elderly-validated or a webcam model.
