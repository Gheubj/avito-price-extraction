# Avito Price Extraction

This repository contains a documentation-first reconstruction of an Avito price extraction study. The original notebooks and private result archives were audited locally, but private data and predictions are not included here.

The V10 notebook and result archive are available in the supplied private bundle. The code path and saved validation artifacts support a partial reconstruction. The reported Stepik leaderboard score is not present in the bundle and remains a reported historical value.

## Current status

**CONDITIONAL GO - HISTORICAL RESULTS VERIFIED, FULL RETRAIN NOT RUN**

The saved V10 validation result is Macro-F1 0.88113. The Stepik value 0.89262 and the V19 value 0.88096 are historical leaderboard reports without an independent leaderboard export in the bundle.

See [the artifact inventory](docs/ARTIFACT_INVENTORY.md), [the V10 reconstruction](docs/V10_RECONSTRUCTION.md), [the final report](docs/FINAL_REPORT.md), and [the release checklist](docs/RELEASE_CHECKLIST.md).

## Local checks

The package has ten pytest test functions covering candidate extraction, `NONE`, metrics, threshold selection, policy fallback, submission validation, and a CPU smoke path. The current environment lacks a working pytest installation, so the six core smoke assertions and Python compilation were run directly. GitHub Actions installs the development dependencies before running pytest and Ruff.

Graphs generated from confirmed aggregate results are in [results/figures](results/figures). The original V10 notebook is preserved under `notebooks/legacy` and is not executed by CI.

## Problem

The competition task was to extract the maximum price a buyer was willing to pay from a marketplace conversation. The output was an exact text span containing the price, or `NONE` when no suitable price was present. The reported evaluation used Macro-F1 across Goods, Realty, Services, and Transport.

## Repository policy

Competition data, user conversations, submissions, credentials, and model weights must not be added until their publication rights are confirmed. The repository currently contains documentation only.

## Planned reconstruction

When the original materials are available, the reconstruction should document data validation, preprocessing, candidate extraction, model training, calibration, threshold selection, inference, and submission generation. Historical prediction replay must remain separate from model training and inference.

## Author and license

Author: Nazar Leshchenko.

No license is applied yet because the ownership and publication status of the source materials have not been established.
