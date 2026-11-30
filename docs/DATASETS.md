# Datasets

Full registry with sources, license status, content and limitations: **`ml/data/DATASETS_REGISTRY.md`**. The separate `fall_detection/` module has a URFD-trained model; the table below concerns the additional main-app ML pipelines:

| Dataset | Source known | License verified | Downloaded here | Loader / preprocessing | EDA script | Training script | Run on real data |
|---|---|---|---|---|---|---|---|
| SisFall accelerometer | yes (doi:10.3390/s17010198) | article CC BY; **data terms to confirm** | no (no internet in the sandbox) | `ml/preprocessing/sisfall.py` | `ml/evaluation/eda_sisfall.py` | `ml/training/train_sisfall.py` | **no** |
| CASAS | partly (casas.wsu.edu, Zenodo records); team's `atmo*.csv` release unconfirmed | **no** | no | `ml/preprocessing/casas.py` | `ml/evaluation/eda_casas.py` | `ml/training/casas_baselines.py` | **no** |
| Fall images (team Kaggle/Drive set) | **partly** (Kaggle URL known; exact team copy/source unverified) | **no** for team copy | no | `ml/preprocessing/fall_images.py` | (counts printed by the script) | `ml/training/train_fall_images.py` | **no** |
| URFD video (separate `fall_detection/` module) | yes | CC BY-NC-SA 4.0 per model card | source files not bundled; model/report included | `fall_detection/src/data/` + feature scripts | `fall_detection/reports/` | `fall_detection/scripts/train_temporal.py` | **yes, documented 70-event benchmark** |

All loaders were tested on files **generated in the real formats** (`ml/tests/`), which proves the code, not any accuracy. The three datasets describe different people and are never joined per person.

## Getting the data (what you must do)
1. Read the license/terms on each source page and write them into the registry.
2. `python -m ml.data.download_datasets status`; place or download files as the registry describes.
3. Run the pipelines in the order in `docs/MODEL_TRAINING.md`.
