# Одинаковая точность, разные вероятности / Same accuracy, different probabilities

## Ключ преподавателя / Instructor key

Сначала выдайте только [лист ученика](../same-accuracy-different-probabilities-ru-en.md). Попросите показать расчёт для T3 до разбора. Ключ открыт, поэтому отметьте, если учащийся видел его заранее.

Start with the [learner worksheet](../same-accuracy-different-probabilities-ru-en.md) alone. Ask to see the calculation for T3 before the discussion. The key is public, so record any prior access.

### 1. Результат / Result

| ID | Факт / Actual | Выбор обоих / Both pick | L(A) | L(B) |
|---|---|---|---:|---:|
| T1 | D | D | 0.26 | 0.26 |
| T2 | E | E | 0.26 | 0.26 |
| T3 | S | D | 1.26 | 0.86 |
| T4 | D | E | 1.26 | 0.86 |
| **Сумма / Sum** | | | **3.04** | **2.24** |
| **Среднее / Mean** | | | **0.76** | **0.56** |

**T3** · S → (0, 0, 1)

- A · 0.6² + 0.3² + (0.1 − 1)² = 0.36 + 0.09 + 0.81 = **1.26**
- B · 0.6² + 0.1² + (0.3 − 1)² = 0.36 + 0.01 + 0.49 = **0.86**

На T3 оба дали теме D вероятность 0.6. Верной теме S помощник B присвоил вероятность 0.3, а A — 0.1. Разница в ошибке составляет 0.40. На T4 происходит то же самое.

On T3 both assigned 0.6 to D. B put 0.3 on the correct topic S, while A put 0.1 on it. The loss gap is 0.40. The same pattern appears on T4.

**Проверка без повторного возведения в квадрат / Cross-check without squaring again**

В каждой тройке стоят одни и те же числа в разном порядке. Сумма квадратов равна 0.46. Раскрыв скобки, получаем L = 1.46 − 2p, где p — вероятность проверенной темы. При p = 0.6, 0.3 и 0.1 получаются 0.26, 0.86 и 1.26 соответственно. Этот короткий расчёт с константой 1.46 подходит только для троек с такой же суммой квадратов.

Every triple uses the same numbers in a different order. Their squares sum to 0.46. Expanding the loss gives L = 1.46 − 2p, where p is the probability of the verified topic. Values of 0.6, 0.3 and 0.1 give losses of 0.26, 0.86 and 1.26 respectively. The shortcut with 1.46 applies only to triples with this same sum of squares.

**Записка / Sample note**

Оба помощника угадали тему в 2 из 4 случаев, а средняя ошибка Брайера у B на 26.32% ниже, чем у A (0.56 против 0.76). По четырём вымышленным заявкам нельзя установить, сохранится ли преимущество на новых данных.

Both assistants got 2 of 4 topics right, and B’s mean Brier loss was 26.32% lower than A’s (0.56 versus 0.76). Four fictional tickets cannot establish whether that advantage will hold on new data.

**Проверка / Check** · 1 − 0.56 / 0.76 = 5 / 19 ≈ 0.263158. Разница в доле правильных ответов равна 0 п.п. / The accuracy difference is 0 percentage points.

### 2. Где меняется вывод / When the conclusion changes

| Проверка / Check | Факты по T1–T4 / Labels for T1–T4 | Среднее A / Mean A | Среднее B / Mean B | Вывод / Reading |
|---|---|---:|---:|---|
| По ID / By ID | D, E, S, D | 0.76 | 0.56 | Меньше у B / B lower |
| Ошибка порядка / Incorrect positional join | S, D, D, E | 0.56 | 0.76 | Ложное преимущество A / Spurious advantage for A |
| Только T4 → S / Only T4 → S | D, E, S, S | 0.66 | 0.66 | Снижение 0% / 0% reduction |

При ошибке порядка у обоих остаётся 2/4, но верными выглядят T3 и T4. Одинаковые итоги по числу попаданий не обнаруживают ошибку соединения. В отдельном варианте T4 потери A и B меняются местами и компенсируют разницу на T3.

The positional join still gives both assistants 2/4, with T3 and T4 now appearing correct. Matching hit counts miss the join error. In the separate T4 scenario, the two losses for T4 swap and cancel the gap on T3.

- **Нет T4 / Missing T4.** Покрытие 3/4. До проверки четвёртой метки оставьте сравнение четырёх заявок открытым. / Coverage is 3/4. Leave the four-ticket comparison open until the fourth label is verified.
- **Идеальная база / Perfect reference.** Если в другом наборе средняя ошибка A равна 0, покажите обе средние. Относительное снижение не определено, даже при двух нулях. / If A’s mean loss is 0 in another dataset, report both means. The relative reduction is undefined, even if both means are zero.

### 3. Оценивание / Scoring

| Наблюдаемый результат / Observable result | Баллы / Points |
|---|---:|
| Четыре метки по ID / Four labels matched by ID | 1 |
| Обе доли правильных ответов / Both accuracy fractions | 1 |
| Четыре ошибки A и четыре ошибки B, по баллу за полностью верный столбец / Four losses per assistant, one point per fully correct column | 2 |
| Обе средние / Both means | 1 |
| Верная база и относительное снижение / Correct reference and relative reduction | 1 |
| Ошибка соединения и переворот вывода / Join error and reversed conclusion | 1 |
| Пересчёт варианта T4 / T4 scenario recalculated | 1 |
| Обе границы расчёта, пропуск и нулевая база / Both limits, missing label and zero reference | 1 |
| Записка разделяет две меры и ограничивает вывод этой выборкой / Note distinguishes both measures and limits the conclusion to this sample | 1 |
| **Всего / Total** | **10** |

### 4. Как проверить формулу / How to check the formula

Для трёх тем складываем квадраты ошибок внутри заявки, затем усредняем по заявкам. Шкала от 0 до 2. При идеальной ошибке 0 относительное снижение равно единице минус отношение средних. Более низкая ошибка сама по себе не доказывает лучшую калибровку.

For three topics, sum squared errors within each ticket and average across tickets. The range is 0 to 2. With a perfect loss of 0, the relative reduction equals one minus the ratio of means. Lower loss alone cannot establish better calibration.

- [scikit-learn 1.7.2 · Формула и шкала / Formula and scale](https://github.com/scikit-learn/scikit-learn/blob/25dee604bae18205b01548348388baf7a1cdfe0e/sklearn/metrics/_classification.py#L3554-L3563)
- [scikit-learn 1.7.2 · Калибровка / Calibration](https://github.com/scikit-learn/scikit-learn/blob/25dee604bae18205b01548348388baf7a1cdfe0e/doc/modules/model_evaluation.rst#L1986-L1995)
- [SpecsVerification 0.5-4 · Относительная оценка / Skill score](https://github.com/cran/SpecsVerification/blob/5a1ef5ce4f869239750f2ac074283263d0a39ca9/R/SkillScore.R#L51-L58)
