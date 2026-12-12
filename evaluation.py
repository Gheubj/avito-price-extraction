import numpy as np
import pandas as pd


def price_f1(target: pd.Series, prediction: pd.Series) -> float:
    target = target.astype(str).to_numpy()
    prediction = prediction.astype(str).to_numpy()
    positive_target = target != "NONE"
    positive_prediction = prediction != "NONE"
    true_positive = np.sum(positive_target & positive_prediction & (target == prediction))
    false_positive = np.sum(positive_prediction & ((~positive_target) | (target != prediction)))
    false_negative = np.sum(positive_target & ((~positive_prediction) | (target != prediction)))
    precision = true_positive / (true_positive + false_positive) if true_positive + false_positive else 0.0
    recall = true_positive / (true_positive + false_negative) if true_positive + false_negative else 0.0
    return 2 * precision * recall / (precision + recall) if precision + recall else 0.0


def macro_f1(frame: pd.DataFrame, prediction: pd.Series) -> dict[str, float]:
    values = {}
    for vertical, group in frame.groupby("vertical", sort=True):
        values[vertical] = price_f1(group["target"], prediction.loc[group.index])
    values["macro_f1"] = float(np.mean(list(values.values()))) if values else 0.0
    return values
