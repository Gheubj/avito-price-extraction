from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "figures"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    metrics = pd.DataFrame(
        [
            ["Initial baseline", 0.7576, "reported"],
            ["Intermediate 1", 0.8564, "reported"],
            ["Intermediate 2", 0.8672, "reported"],
            ["V10 validation", 0.88113, "validation"],
            ["V19 leaderboard", 0.88096, "leaderboard"],
            ["V10 leaderboard", 0.89262, "leaderboard"],
        ],
        columns=["experiment", "macro_f1", "source"],
    )
    colors = metrics.source.map({"validation": "#356859", "leaderboard": "#d1495b", "reported": "#777777"})
    ax = metrics.plot.bar(x="experiment", y="macro_f1", color=colors, legend=False, figsize=(8, 4))
    ax.set_ylabel("Macro-F1")
    ax.set_xlabel("")
    ax.set_ylim(0.7, 0.93)
    ax.tick_params(axis="x", rotation=35)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "experiment_macro_f1.png", dpi=160)
    ax.figure.savefig(OUT / "experiment_macro_f1.svg")
    plt.close(ax.figure)

    vertical = pd.DataFrame(
        {"vertical": ["Goods", "Realty", "Services", "Transport"], "f1": [0.93671, 0.90323, 0.74725, 0.93733]}
    )
    ax = vertical.plot.bar(x="vertical", y="f1", color="#356859", legend=False, figsize=(6, 4))
    ax.set_ylabel("F1")
    ax.set_xlabel("")
    ax.set_ylim(0.6, 1.0)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "v10_validation_by_vertical.png", dpi=160)
    ax.figure.savefig(OUT / "v10_validation_by_vertical.svg")
    plt.close(ax.figure)


if __name__ == "__main__":
    main()
