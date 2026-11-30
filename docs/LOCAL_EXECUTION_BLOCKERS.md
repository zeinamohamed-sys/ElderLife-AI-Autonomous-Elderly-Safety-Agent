# Local execution blockers and exact handoff (24 Nov 2026)

This file records what was independently checked after opening `ElderLife-AI-Completed-Work-2026-11-24.zip`.

## Verified in the available Linux authoring environment

- `python tests/run_all.py`: backend 58 passed, ML 17 passed, computer vision 7 passed, Power BI asset checks 5 passed, Python static-name check passed.
- The runner reports frontend as failed/not run because its dependency tree is incomplete. The API integration tests are skipped when their optional FastAPI/httpx dependencies are absent; the runner's footnote must be read alongside the suite counts.
- `npm ci --no-audit --no-fund` timed out. `npm test` then failed because `esbuild` was missing. Do not report frontend tests or production build as passed.
- Docker CLI is not available in this environment. PostgreSQL and the compose stack have not been started here.
- The uploaded archive contains synthetic demo data only under `ml/data/demo/`. There are no real SisFall raw files, no real CASAS home logs, and no team fall-image collection under the raw-data paths.
- The standalone temporal TCN checkpoint `fall_detection/models/fall_tcn.pt` exists and its separate inference service exists. The main application's `backend/app/vision.py` still uses the synthetic-keypoint logistic model / rule fallback; the standalone temporal TCN is not yet the main camera inference path.
- Power BI source assets and sample CSVs exist, but no `.pbix` file exists. Creating a genuine PBIX requires Power BI Desktop to load the model and save the report.
- The webcam path requires a physical camera and local MediaPipe/OpenCV runtime. It was not tested here.

## Real-data training commands

Only run these after placing the original datasets in the expected directories and verifying their terms/licences in `ml/data/DATASETS_REGISTRY.md`:

```powershell
# SisFall
python -m ml.preprocessing.sisfall ml/data/raw/sisfall
python -m ml.evaluation.eda_sisfall
python -m ml.training.train_sisfall
python ml/export_to_backend.py

# CASAS (at least 3 homes with 45+ usable days, per MODEL_TRAINING.md)
python -m ml.preprocessing.casas ml/data/raw/casas
python -m ml.evaluation.eda_casas
python -m ml.training.casas_baselines --calib-days 30 --rate 0.1

# Team fall images: use the actual image folder and map class IDs to labels
python -m ml.preprocessing.fall_images <images-root> --classes "0:fall,1:standing"
python -m ml.training.train_fall_images
```

Never pass the synthetic demo NPZ with `--real`, and never describe synthetic metrics as real-world accuracy.

## Windows validation

Run `scripts/windows-final-validation.ps1` from the project root in PowerShell. It attempts Python tests, frontend install/tests/build, Docker Compose and health checks, and reports which local dataset folders are populated. It deliberately does not fabricate a PBIX or claim webcam success.

## Remaining human/device steps

1. Supply the real SisFall, CASAS, and fall-image source files, with source URLs and licence/terms.
2. Run Power BI Desktop, import the prepared CSVs, apply `power_bi/power_query.m` and `power_bi/measures.dax`, then save `ElderLife-AI.pbix`.
3. Test the physical webcam and confirm the API receives the event.
4. Run the full login -> person selection -> live camera -> fall event -> verification timeout -> caregiver notification -> escalation workflow against the local database and inspect logs.
