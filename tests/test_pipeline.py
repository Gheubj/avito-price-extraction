import numpy as np
import pandas as pd

from avito_price_extraction.pipeline import V10Policy, calibrate_threshold


def test_threshold_selection() -> None:
    threshold = calibrate_threshold(pd.Series([0.1, 0.8, 0.9]), pd.Series(["NONE", "PRICE", "PRICE"]), np.array([0.2, 0.7]))
    assert threshold == 0.2


def test_policy_keeps_best_candidate_or_none() -> None:
    candidates = pd.DataFrame({"chat_id": ["a", "a", "b"], "candidate": ["x", "y", "z"], "score": [0.2, 0.9, 0.1]})
    result = V10Policy(0.5).apply(candidates)
    assert result.to_dict() == {"a": "y", "b": "NONE"}
