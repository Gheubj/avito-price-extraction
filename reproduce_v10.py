import argparse
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Проверка входов для запуска исторического V10")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--config", type=Path, default=Path("configs/v10.yaml"))
    args = parser.parse_args()
    required = {"train.csv", "val.csv", "test.csv"}
    if args.input.is_dir():
        present = {path.name for path in args.input.iterdir()}
    else:
        raise SystemExit("Input must be an authorized directory with the three CSV files")
    missing = required - present
    if missing:
        raise SystemExit(f"Missing input files: {sorted(missing)}")
    raise SystemExit(
        "Inputs validated. Execute notebooks/legacy/avito_10_two_stage_kaggle.ipynb "
        "in the authorized GPU environment; full training is intentionally not run by CI."
    )


if __name__ == "__main__":
    main()
