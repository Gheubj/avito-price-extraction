from avito_price_extraction.candidates import extract_candidates


def test_extracts_russian_price_formats() -> None:
    assert extract_candidates("Готов заплатить 12 500 руб., максимум 13000₽") == ["12 500 руб.", "13000₽"]


def test_ignores_duplicates() -> None:
    assert extract_candidates("10 000 руб и 10 000 руб") == ["10 000 руб"]


def test_handles_none() -> None:
    assert extract_candidates(None) == []
