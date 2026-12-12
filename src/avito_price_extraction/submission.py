from pathlib import Path

import pandas as pd


def validate_submission(
    frame: pd.DataFrame,
    test_frame: pd.DataFrame | None = None,
    expected_rows: int = 3349,
) -> None:
    required = ["chat_id", "target_price"]
    if frame.columns.tolist() != required:
        raise ValueError(f"Expected columns {required}")
    if len(frame) != expected_rows:
        raise ValueError(f"Expected {expected_rows} rows, got {len(frame)}")
    if frame["chat_id"].eq("").any() or frame["chat_id"].duplicated().any():
        raise ValueError("chat_id must be non-empty and unique")
    if frame["target_price"].eq("").any():
        raise ValueError("target_price must not be empty")
    if test_frame is not None:
        if "chat_id" not in test_frame:
            raise ValueError("test.csv must contain chat_id")
        expected_ids = test_frame["chat_id"].astype(str).tolist()
        actual_ids = frame["chat_id"].astype(str).tolist()
        if actual_ids != expected_ids:
            raise ValueError("Submission chat_id order does not match test.csv")


def build_submission(frame: pd.DataFrame, prediction: pd.Series, output: str | Path) -> pd.DataFrame:
    """Проверяет строки входного файла и сохраняет submission."""
    if "chat_id" not in frame:
        raise ValueError("Input must contain chat_id")
    if len(frame) != len(prediction):
        raise ValueError("Prediction length does not match input")
    result = pd.DataFrame(
        {
            "chat_id": frame["chat_id"].astype(str).to_numpy(),
            "target_price": prediction.astype(str).to_numpy(),
        }
    )
    if result.chat_id.duplicated().any():
        raise ValueError("chat_id must be unique")
    if (result.target_price == "").any():
        raise ValueError("Empty predictions are not allowed")
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output, index=False)
    return result
