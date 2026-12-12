# Reproducibility

The original notebook and private inputs are available in the supplied bundle, but the private inputs are intentionally not in Git. Full training and inference were not run during this audit. The saved result archive supports a private replay and metric inspection.

Before a public release, recover the private inputs through an authorized channel, verify dependency versions and model licenses, and add a lightweight smoke test that does not require the competition data. Do not publish the source data or predictions without explicit permission.

For local checks:

```bash
pip install -e ".[dev]"
pytest -q
ruff check src tests scripts
python scripts/plot_results.py
```

For an authorized historical V10 run, validate a directory containing `train.csv`, `val.csv`, and `test.csv`, then run `notebooks/legacy/avito_10_two_stage_kaggle.ipynb` in the GPU environment described by that notebook. The repository does not run this step automatically.
