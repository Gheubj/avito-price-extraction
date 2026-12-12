# Evaluation audit

The private bundle contains data and predictions, but they were not copied into Git. The following checks were run where saved artifacts allowed it:

- equality of V20 and V21 fallback answers with their V10 references;
- empty V20 change file;
- consistency of V21 accepted-category list and final guard result;

The following checks require the private source data and were not run in the public working tree:

- chat ID overlap and duplicate conversations;
- target leakage;
- split and calibration isolation;
- metric implementation;
- `NONE` handling;
- exact span matching;
- submission row order and completeness;
- random seed and dependency reproducibility.

The audit result is `PARTIAL: SAVED RESULT INTEGRITY CHECKS PASSED; DATA LEAKAGE AND OFFICIAL METRIC AUDIT REQUIRE PRIVATE INPUTS`.
