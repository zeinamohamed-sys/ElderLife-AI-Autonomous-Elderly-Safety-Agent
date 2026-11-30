# Real SisFall preprocessing and training run — 26 Nov 2026

## Input and preprocessing

- Input archive supplied for this handoff: `SisFall_dataset.zip`.
- Parsed 4,505 activity recording files matching the SisFall naming convention; no matched recording files were skipped by the loader.
- Extracted 35,337 feature windows from 38 subjects; 3,596 windows are labelled fall and 31,741 ADL.
- Feature table has 0 missing values. Uses ADXL345 channels, decimation to 50 Hz, 3-second windows, and the subject-wise split defined in `ml/preprocessing/sisfall.py`.
- Processed feature file: `ml/data/processed/sisfall_features.csv.gz`.

## Fall model

Training command:

```bash
python -m ml.training.train_sisfall --fast --max-train 15000
python ml/export_to_backend.py
```

The `--fast` option uses small hyperparameter grids. Training uses subject-wise train/validation/test partitions, selects by validation average precision, and freezes the alert threshold before evaluating the test partition. The resulting HistGradientBoosting model was exported to `backend/app/models/accel_fall.joblib`.

Held-out test results from `ml/reports/real_sisfall_fall_metrics.json`:

| Metric | Result |
|---|---:|
| ROC-AUC | 0.9999 |
| Average precision | 0.9990 |
| Recall | 0.9853 |
| Precision | 0.9946 |
| False alarms / ADL window | 0.00061 |
| TP / FP / FN / TN | 739 / 4 / 11 / 6509 |
| Frozen threshold | 0.929 |

The activity model report records macro-F1 = 0.6976.

## Interpretation and limitations

These are held-out-subject results on SisFall, a dataset of simulated falls and activities—not evidence of performance with real residents or a live camera. SisFall has simulated falls from only one elderly participant (SE06); the model's test falls are from adult participants. The reported high scores must not be presented as real-world clinical or home-safety accuracy. False alarms and missed falls must be evaluated with additional datasets and on-device testing. SisFall data-file redistribution terms should be checked before publishing or redistributing derived artifacts.

## Test status after model export

`python tests/run_all.py` completed: backend 58 passed, ML 17 passed, computer vision 7 passed, Power BI assets 5 passed, static-name check 1 passed. The runner notes API integration tests are skipped if FastAPI/httpx are absent. Frontend tests/build were not run because frontend dependencies are not installed. These tests include generated/synthetic inputs and do not validate live camera, browser-to-API, Docker/PostgreSQL, or production deployment.
