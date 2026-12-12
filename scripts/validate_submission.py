import argparse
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--test", type=Path)
    args = parser.parse_args()
    frame = pd.read_csv(args.path, dtype=str, keep_default_na=False)
    test_frame = None
    if args.test is not None:
        test_frame = pd.read_csv(args.test, dtype=str, keep_default_na=False)
    try:
        validate_submission(frame, test_frame=test_frame)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    print(f"valid submission: {len(frame)} rows")


if __name__ == "__main__":
    main()
