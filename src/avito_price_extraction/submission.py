from pathlib import Path

import pandas as pd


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
