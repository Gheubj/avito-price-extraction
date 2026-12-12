# Final report

## Status

`CONDITIONAL GO - HISTORICAL RESULTS VERIFIED, FULL RETRAIN NOT RUN`

## Findings

The supplied bundle contains the original V10 notebook, 25 notebooks in total, saved result archives, predictions, logs, screenshots, and private datasets. The manifest hashes match the extracted files. Saved validation metrics and fallback equality were checked without modifying the source artifacts.

## Reconstructed V10

Partially reconstructed from the original notebook and saved V10 results. The pipeline is documented in `docs/V10_RECONSTRUCTION.md`. Full retraining was not run.

## Publication readiness

The repository is suitable for a private or documentation-only review. It is not ready for public release of data, predictions, screenshots, logs, or weights. Publication rights for the competition materials remain unconfirmed.

## Implementation

The repository now includes a lightweight package for candidate extraction, exact-span Macro-F1, threshold calibration, V10-style score policy, and submission validation. The original V10 notebook is preserved unchanged under `notebooks/legacy`. A separate reproduction notebook, EDA notebook, aggregate-result plotting script, configuration, and GitHub Actions workflow are included.

## Checks

- 10 pytest test functions were added.
- 6 core CPU smoke assertions passed directly.
- Python compilation passed for `src`, `tests`, and `scripts`.
- Two notebooks passed JSON validation.
- Aggregate PNG and SVG plots were generated.
- Manifest hashes and secret scans passed.
- GitHub Actions was not run remotely because GitHub authentication is invalid.

## GitHub status

Local Git initialization was blocked because the pre-existing `.git` directory is read-only and empty. GitHub repository creation was blocked because the configured `gh` token is invalid. No remote repository was created and no files were uploaded.
