# Artifact inventory

Audit date: 2026-12-11.

The supplied ZIP was searched recursively, including nested ZIP members. The archive contains 82 files and has a total uncompressed size of 78,954,472 bytes. The archive itself and all private directories remain outside Git.

| Path | Type | Size | SHA256 | Code | Metrics | Predictions | Reproducible |
|---|---|---:|---|---|---|---|---|
| notebooks/avito_10_two_stage_kaggle.ipynb | V10 source notebook | 38424 | `404981736cccd1378683f457abde7590689d9ee57f5b6d24b8d611afb5a6da06` | Yes | Yes | Indirectly | Partial |
| results_private/avito_v10_results.zip | V10 saved results | 1316436 | `e4a67d31aa7b1ccb2ecd727cf00137b53053998ea40da4f2d7929f60c7062b0a` | No | Yes | Yes | Partial |
| results_private/avito_v19_results.zip | V19 saved results | 186215 | `a4c2f3cd7d89ebb1fdc63e71c4bb96c29f597746c706112fa026fbabaa6cdfd4` | No | Yes | Yes | Partial |
| results_private/avito_v20_results.zip | V20 saved results | 2577470 | `6e57c249df38a7aaf839725b140698f65562aca9b6a658b8ea59854aa94a4d94` | No | Yes | Yes | Partial |
| results_private/avito_v21_hardneg_results.zip | V21 saved results | 264494 | `5bf809ef5bc5cf80431012814660c79aaee5113f362ff0931421cd9a725a6394` | No | Yes | Yes | Partial |
| datasets_private/* | Source data and derived splits | 4,821,316 and 5,034,536 | Recorded in MANIFEST.json | No | No | Yes | Not publishable |

Missing categories include notebooks, Python scripts, archives, CSV or JSON results, logs, checkpoints, data, submissions, Colab exports, and Kaggle materials.

The V10 validation metrics and equality of V20 and V21 fallback predictions are verified against saved files. The reported V10 Stepik score of 0.89262 remains `REPORTED`, not independently verified.
