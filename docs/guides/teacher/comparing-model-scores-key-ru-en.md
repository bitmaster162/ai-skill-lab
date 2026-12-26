# Сравнение показателей моделей / Comparing model scores

## Только преподавателю / Instructor only

Выдавайте ученику только файл `comparing-model-scores-ru-en.md`. Разделение файлов в открытом репозитории не обеспечивает секретность ключа.

Share only `comparing-model-scores-ru-en.md` with learners. Separate files in a public repository do not keep the answer key confidential.

Источник / Source — [arXiv:2412.13702v2, §2.6, Table 2](https://arxiv.org/html/2412.13702v2).

## 1. Контрольные расчёты / Answer key

**Δ (pp) = Typhoon2 − baseline**

Сравниваются модели одной пары по одинаковой метрике. Все разности выражены в процентных пунктах.

Compare models within each pair on the same metric. All differences are expressed in percentage points.

| Пара / Pair | ThaiExam | IC | TGAT |
|---|---|---|---|
| 1B | 26.83 − 25.38 = **+1.45** | 16.84 − 20.00 = **−3.16** | 49.23 − 32.30 = **+16.93** |
| 3B | 44.53 − 40.42 = **+4.11** | 40.00 − 46.31 = **−6.31** | 69.23 − 63.07 = **+6.16** |
| 70B | 63.38 − 60.74 = **+2.64** | 69.47 − 67.36 = **+2.11** | 66.15 − 66.15 = **0.00** |

Ноль означает равенство оценок при точности публикации.

Zero indicates equal scores at the published precision.

## 2. Образец вывода / Sample conclusion

**RU.** В шести сравнениях оценка Typhoon2 выше базовой, в двух ниже, в одном оценки совпадают. Для пары 1B разность на TGAT составляет +16.93 п.п., а для пары 3B на IC составляет −6.31 п.п.

**EN.** Typhoon2 scores higher in six comparisons, lower in two and ties in one. The difference is +16.93 pp on TGAT for the 1B pair and −6.31 pp on IC for the 3B pair.

## 3. Ограничения / Limitations

### Загрязнение тестовых данных / Test data contamination

Пересечение обучающих и тестовых данных может завысить оценку способности модели справляться с ранее неизвестными заданиями.

Overlap between training and test data may inflate estimates of model performance on unseen tasks.

### Насыщение тестов / Benchmark saturation

Насыщение теста может снижать его способность различать возможности моделей.

Benchmark saturation may reduce a benchmark's ability to distinguish model performance.

Авторы публикации отмечают оба риска. Фактическая величина их влияния на приведённые оценки неизвестна.

The authors flag both risks. The actual magnitude of their effects on these scores is unknown.

## 4. Оценивание / Scoring

| Критерий / Criterion | Баллы / Points |
|---|---:|
| Девять разностей / Nine differences | 9 |
| Обобщение результатов / Overall conclusion | 1 |
| Два числовых примера из разных пар / Two numerical examples from different pairs | 1 |
| Первый риск и объяснение его влияния / First risk and its explained impact | 1 |
| Второй риск и объяснение его влияния / Second risk and its explained impact | 1 |
| **Всего / Total** | **13** |

**9 + 1 + 1 + 1 + 1 = 13**

### Баллы за одну расчётную клетку / Points per calculation cell

| Баллы / Points | Условие / Condition |
|---|---|
| 1 | Правильная разность в процентных пунктах. / Correct difference in percentage points. |
| 0.5 | Видна правильная подстановка исходных чисел в требуемом порядке, допущена арифметическая ошибка. / The correct values are visibly substituted in the required order, with an arithmetic error. |
| 0 | Неверный результат без правильной видимой подстановки. / Incorrect result without a visibly correct substitution. |

За два числовых примера из разных пар начисляется по 0.5 балла за каждый правильный пример.

Award 0.5 points for each correct numerical example drawn from a different pair.

Если ключ раскрыт преждевременно, отметьте затронутые ответы как «не наблюдались». Самостоятельный итоговый балл из 13 не устанавливается.

If the key is disclosed prematurely, mark affected answers as “not observed.” Do not assign an independent score out of 13.
