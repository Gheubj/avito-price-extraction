import pandas as pd
import pytest

from avito_price_extraction.submission import build_submission
from scripts.validate_submission import validate_submission


def test_submission_schema(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["a", "b"]})
    result = build_submission(frame, pd.Series(["x", "NONE"]), tmp_path / "answer.csv")
    assert list(result.columns) == ["chat_id", "target_price"]


def test_submission_uses_row_order_not_prediction_index(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["a", "b"]})
    prediction = pd.Series(["x", "y"], index=[10, 11])
    result = build_submission(frame, prediction, tmp_path / "answer.csv")
    assert result["target_price"].tolist() == ["x", "y"]


def test_submission_rejects_duplicate_ids(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["a", "a"]})
    with pytest.raises(ValueError, match="unique"):
        build_submission(frame, pd.Series(["x", "y"]), tmp_path / "answer.csv")


def test_validate_competition_format_and_order() -> None:
    test = pd.DataFrame({"chat_id": ["a", "b"]})
    submission = pd.DataFrame({"chat_id": ["a", "b"], "target_price": ["x", "NONE"]})
    validate_submission(submission, test_frame=test, expected_rows=2)


def test_validate_rejects_wrong_column_name() -> None:
    submission = pd.DataFrame({"chat_id": ["a"], "target": ["x"]})
    with pytest.raises(ValueError, match="target_price"):
        validate_submission(submission, expected_rows=1)


def test_validate_rejects_wrong_order() -> None:
    test = pd.DataFrame({"chat_id": ["a", "b"]})
    submission = pd.DataFrame({"chat_id": ["b", "a"], "target_price": ["x", "NONE"]})
    with pytest.raises(ValueError, match="order"):
        validate_submission(submission, test_frame=test, expected_rows=2)
