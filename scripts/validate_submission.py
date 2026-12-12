import argparse

import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    args = parser.parse_args()
    frame = pd.read_csv(args.path, dtype=str, keep_default_na=False)
    required = {"chat_id", "target"}
    if set(frame.columns) != required:
        raise SystemExit(f"Expected columns {sorted(required)}")
    if frame.chat_id.duplicated().any() or frame.chat_id.eq("").any():
        raise SystemExit("chat_id must be non-empty and unique")
    if frame.target.eq("").any():
        raise SystemExit("target must not be empty")
    print(f"valid submission: {len(frame)} rows")


if __name__ == "__main__":
    main()
