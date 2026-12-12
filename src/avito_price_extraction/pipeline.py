from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass
class V10Policy:
    threshold: float
    fallback: str = "NONE"

    def apply(self, candidates: pd.DataFrame) -> pd.Series:
        required = {"chat_id", "candidate", "score"}
        missing = required.difference(candidates.columns)
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")
        ranked = candidates.sort_values(["chat_id", "score"], ascending=[True, False])
        best = ranked.groupby("chat_id", sort=False).first()
        accepted = best["score"].astype(float) >= self.threshold
        return best["candidate"].where(accepted, self.fallback)


def calibrate_threshold(scores: pd.Series, labels: pd.Series, thresholds: np.ndarray) -> float:
    best_threshold = float(thresholds[0])
    best_f1 = -1.0
    for threshold in thresholds:
        prediction = np.where(scores.to_numpy() >= threshold, "PRICE", "NONE")
        target = labels.astype(str).to_numpy()
        tp = np.sum((prediction == "PRICE") & (target == "PRICE"))
        fp = np.sum((prediction == "PRICE") & (target != "PRICE"))
        fn = np.sum((prediction != "PRICE") & (target == "PRICE"))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        if f1 > best_f1:
            best_f1, best_threshold = f1, float(threshold)
    return best_threshold
