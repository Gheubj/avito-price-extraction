import argparse
from pathlib import Path

import pandas as pd

from avito_price_extraction.submission import validate_submission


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
