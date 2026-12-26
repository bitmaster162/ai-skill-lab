# Когда первое место делят двое / When first place is shared

## Только преподавателю / Instructor only

Выдавайте только файл `rank-and-ties-ru-en.md`. Ключ в открытой ветке не является секретным. При преждевременном раскрытии ключа независимая оценка затронутой работы невозможна.

Share only `rank-and-ties-ru-en.md`. An answer key in a public branch is not confidential. Early disclosure prevents independent assessment of the affected work.

Источник / Source — [arXiv:2510.27413v2, Table 2, Appendix A.6.1–A.6.2](https://arxiv.org/html/2510.27413v2).

## 1. Два набора рангов / Two sets of ranks

| Набор / Set | Расчёт MRR / MRR calculation | Доля ранга 1 / Rank-1 share |
|---|---|---|
| A | `(1 + 1 + 1 + 0.25 + 0.25) / 5 = 0.70` | `3/5 = 60%` |
| B | `(1 + 1 + 0.5 + 0.5 + 0.5) / 5 = 0.70` | `2/5 = 40%` |

Одинаковый MRR совместим с разными долями первых мест. В этих примерах нет ничьих, поэтому выбор максимума даёт соответственно 60% и 40% правильных ответов.

Equal MRR values can correspond to different rank-1 shares. These examples have no ties, so selecting the maximum yields 60% and 40% accuracy, respectively.

## 2. Выбор одного кандидата / Selecting one candidate

Сходства X, Y, Z равны 2, 2, 0. Верен X.

The similarity scores for X, Y, Z are 2, 2, 0. X is correct.

| Проверка / Check | Ответ / Answer |
|---|---|
| Число кандидатов выше X / Candidates above X | 0 |
| Ранг X / Rank of X | 1 |
| Вклад в MRR / Contribution to MRR | 1 |
| Единственный максимум / Unique maximum | Нет / No |
| Первый максимум / First maximum | X — верно / correct |
| Последний максимум / Last maximum | Y — неверно / incorrect |

Одинаковый ранг допускает разные результаты одиночного выбора. Для воспроизводимой оценки точности необходимо определить правило разрешения ничьих.

The same rank can yield different single-answer outcomes. Reproducible accuracy evaluation requires a specified tie-breaking rule.

## 3. Опубликованные показатели / Published metrics

Orthogonal Procrustes · Llama-IT layer 19 · Gemma Scope

| Gemma Scope | MRR | MPP |
|---|---:|---:|
| 16k | 0.97 | 0.92 |
| 65k | 0.97 | 0.94 |

### Образец вывода / Sample conclusion

**RU.** MRR показывает среднее обратных рангов верного кандидата. Обе конфигурации имеют MRR 0.97 при указанной точности, а MPP составляет 0.92 и 0.94. Из этих средних нельзя установить, что ровно 97% одиночных ответов верны. Для определения точной доли необходимы результаты отдельных запросов и правило выбора при ничьей.

**EN.** MRR is the mean reciprocal rank of the correct candidate. Both configurations have an MRR of 0.97 at the reported precision, while their MPP values are 0.92 and 0.94. These averages do not establish that exactly 97% of single-answer selections are correct. Determining the exact share requires query-level results and a tie-breaking rule.

MPP характеризует среднюю нормированную вероятность верного кандидата. Эти показатели сами по себе не устанавливают калибровку вероятностей.

MPP describes the mean normalized probability assigned to the correct candidate. These metrics alone do not establish probability calibration.

## ★ Дополнительная задача / Bonus challenge

### Общая граница / General bound

Пусть `p` — доля запросов, для которых событие выполняется, а `m` — среднее при равных весах запросов.

Let `p` be the share of queries satisfying an event and `m` the mean with equally weighted queries.

Если вклад внутри события не превышает 1, а вне события не превышает 0.5, то выполняется следующее неравенство.

If the contribution is at most 1 inside the event and at most 0.5 outside it, the following inequality holds.

`m ≤ p + (1 − p) × 0.5 = 0.5 + 0.5p`

`p ≥ 2m − 1`

### Доля ранга 1 / Rank-1 share

При ранге выше 1 по числовому значению обратный ранг не превышает 0.5. Ранг 1 включает случаи равенства на первом месте.

For numerical ranks greater than 1, reciprocal rank is at most 0.5. Rank 1 includes ties at the top.

При округлении MRR до 0.97 консервативная нижняя граница исходного среднего составляет 0.965.

With MRR rounded to 0.97, a conservative lower bound on the underlying mean is 0.965.

`p ≥ 2 × 0.965 − 1 = 0.93`

Обе конфигурации / Both configurations — **≥ 93%**.

### Единственный верный максимум / Unique correct maximum

При ненулевом разбросе сходств z-нормировка сохраняет порядок кандидатов. Монотонный softmax сохраняет этот порядок и равенства.

With nonzero variation in similarities, z-score normalization preserves candidate ordering. A monotonic softmax preserves this ordering and ties.

Если верный кандидат не является единственным максимумом, существует другой кандидат с не меньшей вероятностью. Поскольку сумма вероятностей равна 1, вероятность верного кандидата не превышает 0.5.

If the correct candidate is not the unique maximum, another candidate has at least as much probability. Since probabilities sum to 1, the correct candidate's probability cannot exceed 0.5.

| Gemma Scope | Нижняя граница MPP / MPP lower bound | Расчёт / Calculation | Нижняя граница доли / Share lower bound |
|---|---:|---|---:|
| 16k | 0.915 | `2 × 0.915 − 1` | **≥ 83%** |
| 65k | 0.935 | `2 × 0.935 − 1` | **≥ 87%** |

Эти условные нижние границы выведены для упражнения из округлённых средних. Фактические частоты данным расчётом не измерялись.

These conditional lower bounds are derived for the exercise from rounded means. The calculation does not measure the actual frequencies.

## 4. Оценивание / Scoring

| Критерий / Criterion | Баллы / Points |
|---|---:|
| Два правильных MRR / Two correct MRR values | 2 |
| Две правильные доли ранга 1 / Two correct rank-1 shares | 2 |
| Ранг X и проверка единственности / Rank of X and uniqueness check | 1 |
| Оба правила выбора и их результаты / Both selection rules and outcomes | 1 |
| Различение MRR и MPP / Distinguishing MRR from MPP | 1 |
| Обоснованный вердикт с ограничением / Justified verdict with a limitation | 1 |
| **Основной результат / Core score** | **8** |

### Бонус / Bonus

- 1 балл за обоснованную границу доли ранга 1 с учётом округления. / 1 point for a justified rank-1 bound accounting for rounding.
- 1 балл за обоснование ограничения 0.5 и обе границы из MPP. / 1 point for explaining the 0.5 limit and deriving both MPP bounds.

Бонус оценивается отдельно из 2 баллов. Он не изменяет основной результат из 8 баллов.

Score the bonus separately out of 2 points. It does not change the core score out of 8.
