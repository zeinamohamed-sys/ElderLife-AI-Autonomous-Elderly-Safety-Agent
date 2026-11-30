import numpy as np
from app import unimib_model

def test_unimib_artifact_loads_and_predicts():
    model = unimib_model.load(force=True)
    assert model is not None, unimib_model.info()
    sample = np.zeros((151, 3), dtype=float).tolist()
    result = unimib_model.predict_window(sample)
    assert result is not None
    assert set(result) == {"fall", "probability", "threshold", "data", "model"}
    assert 0 <= result["probability"] <= 1

def test_unimib_window_validation():
    assert unimib_model.validate_window([[0,0,0]] * 151) is None
    assert unimib_model.validate_window([[0,0,0]] * 150)
    assert unimib_model.validate_window([[0,0]] * 151)
