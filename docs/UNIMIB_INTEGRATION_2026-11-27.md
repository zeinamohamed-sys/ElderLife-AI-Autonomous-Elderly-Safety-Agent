# UniMiB-SHAR integration note — 27 Nov 2026

## What changed

- Added `backend/app/models/unimib_fall_extratrees.joblib` from the supplied UniMiB model package.
- Added `backend/app/unimib_model.py` with artifact/feature-count/label checks and input validation.
- Added independent routes `GET /sensor/unimib/model` and `POST /sensor/unimib`.
- Added the `UniMiBAccelWindow` request schema and regression tests.
- Kept the SisFall endpoint and its 150×3 window contract unchanged. UniMiB expects 151×3 samples; do not route one dataset's windows into the other model.

## Verification

- UniMiB module tests: 2 passed.
- Backend test suite: 60 passed.
- Frontend tests/build: not run; `frontend/node_modules` is absent in this environment.
- Live device/camera, Docker/PostgreSQL, and full browser-to-API flow: not tested here.

## Safety and validity

The supplied UniMiB evaluation is one subject-grouped holdout (accuracy 97.84%, fall precision 95.89%, recall 98.13%, F1 97.00%). This is a research baseline, not a real-world elderly or clinical validation. The model is smartphone accelerometer input, not webcam pose detection. Existing confirmation/escalation flow is retained; predictions must not be treated as medical advice or an autonomous emergency determination.
