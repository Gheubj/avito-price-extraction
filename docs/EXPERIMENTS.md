# Experiments

The bundle contains notebooks and saved result archives. Metrics below are separated by evidence type. Validation values from saved CSV or JSON files are independently checked against the archive. Leaderboard values remain historical reports.

| ID | Description | Reported result | Evidence in checkout | Status |
|---|---|---:|---|---|
| Initial baseline | Initial baseline | 0.7576 | None | REPORTED |
| Intermediate | Intermediate result | 0.8564 | None | REPORTED |
| Intermediate | Intermediate result | 0.8672 | None | REPORTED |
| V10 | Selected logistic policy, validation | 0.88113 | `avito_v10_results.zip/validation_metrics.csv` | VERIFIED |
| V10 | Stepik leaderboard | 0.89262 | Historical report only | REPORTED |
| V19 | Family Vote, saved validation | 0.89535 for V11 CatBoost reference; 0.88096 leaderboard report | `historical_metrics.csv`; historical report | PARTIALLY_VERIFIED |
| V20 | Conservative selection | No accepted changes; saved answer equals V10 | `selection.json`, `answer.csv`, `answer_V10.csv` | VERIFIED |
| V21 | Hard-negative cross-encoder | No accepted categories; fallback equals V10 | `summary.json`, `selection.csv`, saved answers | VERIFIED |

The exact data and model inputs remain private. The V10 notebook documents the architecture and split logic, while result archives provide the saved metrics and predictions.
