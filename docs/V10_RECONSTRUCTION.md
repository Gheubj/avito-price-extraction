# Как устроен V10

## Evidence

The source notebook is `notebooks/legacy/avito_10_two_stage_kaggle.ipynb`, SHA256 `404981736cccd1378683f457abde7590689d9ee57f5b6d24b8d611afb5a6da06`. Its documented model is `ai-forever/ruRoberta-large`.

The notebook uses a fixed train split with `random_state=42`, a calibration split, a validation split, and a test split. It loads V7 predictions and V9 Services candidate scores. It extracts price spans, trains a chat-level detector, then trains a candidate verifier in general and Services stages. Candidate scores are normalized on calibration data, combined with V7/V9 and QA features, and passed to logistic or alternative meta-models. Thresholds are chosen with nested calibration cross-fitting. Validation is used for diagnostics, not selection.

Only Services is intended to change in the final V10 output. The saved summary records `logistic` as the selected method, while the `two_stage` candidate has a higher saved validation score. This difference is important: the selection policy is based on calibration cross-fitting, not on the validation maximum.

## Saved validation result

The saved `validation_metrics.csv` gives the selected logistic method:

| Vertical | F1 |
|---|---:|
| Goods | 0.93671 |
| Realty | 0.90323 |
| Services | 0.74725 |
| Transport | 0.93733 |
| Macro-F1 | 0.88113 |

This is a local validation result, not a leaderboard score. The reported Stepik score 0.89262 is not independently verified by an exported leaderboard artifact.

## Replay and retraining

The result archive contains saved predictions and can support a private replay comparison. It does not by itself make a fresh training run reproducible without the private input files, model downloads, GPU resources, and compatible dependencies. No full retraining was run during this audit.
