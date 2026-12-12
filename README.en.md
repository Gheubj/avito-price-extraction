# Avito Price Extraction

The task was to find the maximum price a buyer was willing to pay in a marketplace conversation. The answer had to be an exact text span or `NONE`. The reported metric was Macro-F1 across Goods, Transport, Realty, and Services.

The original V10 used a two-stage model: a chat-level detector and a candidate verifier. Services received a separate fine-tuning stage. V7 and V9 scores, detector scores, and candidate features were fused on a calibration split. The original notebook is preserved unchanged at `notebooks/legacy/avito_10_two_stage_kaggle.ipynb`.

| Variant | Validation Macro-F1 | Stepik | Status |
| --- | ---: | ---: | --- |
| V10 | 0.88113 | 0.89262 | saved validation, initial submission result |
| V19 | not separately available | 0.88096 | historical result |

The Stepik value was not confirmed by a separate leaderboard export. The code in `src/` is a small tested utility layer, not a full replacement for the GPU training pipeline in the original notebook.

Install development dependencies and run:

```bash
python -m pip install -e ".[dev]"
pytest -q
ruff check src tests scripts
```

The repository includes aggregate results and figures, but no competition data, conversations, predictions, model weights, or private archives. Full training is not part of the automated checks.
