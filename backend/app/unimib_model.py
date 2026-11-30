"""Optional UniMiB-SHAR accelerometer baseline. Separate from the SisFall 150x3 model.
UniMiB model expects 151x3 samples flattened in row-major order (453 features).
It was evaluated on a single subject-grouped holdout; not validated for elderly residents.
"""
import os
from pathlib import Path

MODEL_PATH = os.getenv("UNIMIB_MODEL_PATH", str(Path(__file__).parent / "models" / "unimib_fall_extratrees.joblib"))
SAMPLES = 151
AXES = 3
_state = {"loaded": False, "model": None, "reason": None}


def load(force=False):
    if _state["loaded"] and not force:
        return _state["model"]
    _state.update(loaded=True, model=None, reason=None)
    try:
        import joblib
        if not os.path.isfile(MODEL_PATH):
            _state["reason"] = f"model file not found: {MODEL_PATH}"
            return None
        model = joblib.load(MODEL_PATH)
        if getattr(model, "n_features_in_", None) != SAMPLES * AXES:
            _state["reason"] = "model feature count mismatch; expected 453"
            return None
        if list(getattr(model, "classes_", [])) != [1, 2]:
            _state["reason"] = "unexpected label mapping; expected 1=ADL, 2=Fall"
            return None
        _state["model"] = model
    except Exception as exc:
        _state["reason"] = f"could not load UniMiB model: {exc}"
    return _state["model"]


def info():
    model = load()
    return {"available": model is not None, "reason": _state["reason"], "dataset": "UniMiB-SHAR",
            "expected_samples": SAMPLES, "axes": ["x", "y", "z"], "label_mapping": {"1": "ADL", "2": "Fall"},
            "validation": "single subject-grouped holdout; research baseline only"}


def validate_window(window):
    if not isinstance(window, list) or len(window) != SAMPLES:
        return f"window must contain exactly {SAMPLES} samples"
    for row in window:
        if not isinstance(row, (list, tuple)) or len(row) != AXES:
            return "each sample must be [x, y, z]"
        for value in row:
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not (-100 <= value <= 100) or value != value:
                return "sample values must be finite numeric values within [-100, 100]"
    return None


def predict_window(window):
    model = load()
    if model is None:
        return None
    import numpy as np
    arr = np.asarray(window, dtype=np.float32).reshape(1, SAMPLES * AXES)
    probs = model.predict_proba(arr)[0]
    fall_index = list(model.classes_).index(2)
    probability = float(probs[fall_index])
    return {"fall": bool(probability >= 0.5), "probability": round(probability, 4),
            "threshold": 0.5, "data": "UniMiB-SHAR", "model": "ExtraTrees"}
