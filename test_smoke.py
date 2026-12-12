import pandas as pd

from avito_price_extraction.candidates import extract_candidates
from avito_price_extraction.submission import build_submission


def test_cpu_smoke(tmp_path) -> None:
    frame = pd.DataFrame({"chat_id": ["1"], "text": ["Могу заплатить 15 000 руб"]})
    candidates = extract_candidates(frame.loc[0, "text"])
    assert candidates == ["15 000 руб"]
    build_submission(frame, pd.Series([candidates[0]]), tmp_path / "answer.csv")
