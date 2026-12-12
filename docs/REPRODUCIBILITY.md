# Как проверить проект

Публичная часть проекта запускает только небольшие проверки. Исходные данные и закрытые кеши не входят в Git, поэтому полное обучение V10 здесь не воспроизводится.

```bash
python -m pip install -e ".[dev]"
pytest -q
ruff check src tests scripts
python scripts/plot_results.py
```

## Полная цепочка V10

Оригинальная цепочка требует GPU и закрытые входные файлы. Указанные notebooks не переписаны и запускаются в порядке, который следует из их сохранённых зависимостей:

1. Подготовить `train.csv`, `val.csv` и `test.csv` в одном архиве или в доступной директории. Notebook проверяет SHA256 ожидаемых файлов.
2. Запустить `notebooks/legacy/avito_07_xlmr_ensemble.ipynb`. Он обучает V7 и создаёт `V7_calibration_predictions.csv`, `V7_validation_predictions.csv` и `V7_test_predictions.csv` в каталоге `avito_v7_results`.
3. Передать эти три файла вместе с исходными данными в `notebooks/legacy/avito_09_xlmr_services_kaggle.ipynb`. Он создаёт `V9_calibration_predictions.csv`, `V9_validation_predictions.csv`, `V9_test_predictions.csv` и соответствующие `V9_*_service_candidates.csv` в каталоге `avito_v9_private`.
4. Передать данные, V7 cache и результаты V9 в `notebooks/legacy/avito_10_two_stage_kaggle.ipynb`. Он обучает detector и verifier, настраивает объединение на calibration и сохраняет `answer.csv`, `V10_*_predictions.csv` и диагностические таблицы в каталоге `avito_v10_private`.
5. Проверить итоговый файл скриптом `scripts/validate_submission.py` и сохранить его с колонками `chat_id,target_price` в порядке тестового файла.

V7 может работать без V6 cache. Поэтому V6 не является обязательным входом V10. В исходных материалах нельзя установить, использовался ли V6 cache в том запуске, который дал исторический результат V7. V8 в V10 не загружается и не является транзитивной зависимостью, хотя сохранённые результаты V8 были частью исторического исследования.

В исходных notebooks зафиксированы основные зависимости: Python с NumPy, pandas, scikit-learn и PyTorch, `transformers==4.48.3`, `sentencepiece`, `catboost` для V7 и `tqdm`. V7 использует `FacebookAI/xlm-roberta-large`, V9 использует ту же модель, V10 использует `ai-forever/ruRoberta-large`. Для V9 и V10 нужен GPU; V9 и V10 рассчитаны на общий микробатч 4, `ACCUM=8`, `MAX_LEN=256`, две GPU допускаются через DataParallel.

`random_state=42` используется для фиксированного разбиения данных. `SEED=321` используется V10 для инициализации Python, NumPy и PyTorch. Это разные параметры.

Публичный `requirements.txt` предназначен для CPU-проверок и не включает тяжёлые GPU-зависимости автоматически. Это ограничение нужно учитывать при передаче решения организаторам.
