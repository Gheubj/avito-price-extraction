import pandas as pd
import pytest

from avito_price_extraction.submission import build_submission


def test_submission_schema(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["a", "b"]})
    result = build_submission(frame, pd.Series(["x", "NONE"]), tmp_path / "answer.csv")
    assert list(result.columns) == ["chat_id", "target"]


def test_submission_uses_row_order_not_prediction_index(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["a", "b"]})
    prediction = pd.Series(["x", "y"], index=[10, 11])
    result = build_submission(frame, prediction, tmp_path / "answer.csv")
    assert result["target"].tolist() == ["x", "y"]


def test_submission_rejects_duplicate_ids(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["a", "a"]})
    with pytest.raises(ValueError, match="unique"):
        build_submission(frame, pd.Series(["x", "y"]), tmp_path / "answer.csv")
