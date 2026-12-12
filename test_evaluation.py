import pandas as pd

from avito_price_extraction.evaluation import macro_f1, price_f1


def test_price_f1_exact_span() -> None:
    target = pd.Series(["10 000 руб", "NONE", "5 000 руб"])
    prediction = pd.Series(["10 000 руб", "5 000 руб", "NONE"])
    assert price_f1(target, prediction) == 2 / 3


def test_macro_f1_by_vertical() -> None:
    frame = pd.DataFrame({"vertical": ["Goods", "Realty"], "target": ["x", "NONE"]})
    values = macro_f1(frame, pd.Series(["x", "NONE"]))
    assert values == {"Goods": 1.0, "Realty": 0.0, "macro_f1": 0.5}
