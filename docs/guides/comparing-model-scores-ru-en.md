# Сравнение показателей моделей / Comparing model scores

## Лист ученика / Learner worksheet

**Цель.** Сравнить опубликованные показатели моделей и определить границы интерпретации результатов.

**Goal.** Compare published model scores and identify the limits of their interpretation.

## Исходные данные / Source data

| Пара / Pair | Роль / Role | Модель / Model | ThaiExam | IC | TGAT |
|---|---|---|---:|---:|---:|
| 1B | Базовая / Baseline | Llama3.2-1B | 25.38 | 20.00 | 32.30 |
| 1B | Typhoon2 | Typhoon2-Llama-1B-base | 26.83 | 16.84 | 49.23 |
| 3B | Базовая / Baseline | Llama3.2-3B | 40.42 | 46.31 | 63.07 |
| 3B | Typhoon2 | Typhoon2-Llama-3B-base | 44.53 | 40.00 | 69.23 |
| 70B | Базовая / Baseline | Llama3.1-70B | 60.74 | 67.36 | 66.15 |
| 70B | Typhoon2 | Typhoon2-Llama-70B-base | 63.38 | 69.47 | 66.15 |

Источник / Source — [arXiv:2412.13702v2, §2.6, Table 2](https://arxiv.org/html/2412.13702v2).

В обеих языковых версиях десятичный разделитель — точка.

Both language versions use a decimal point.

## 1. Расчёт / Calculation

В каждой паре вычтите оценку базовой модели из оценки Typhoon2 по той же метрике. Выразите разность в процентных пунктах (п.п.) и округлите до сотых.

Within each pair, subtract the baseline score from the Typhoon2 score on the same metric. Express the difference in percentage points (pp) and round to two decimal places.

**Δ (pp) = Typhoon2 − baseline**

| Пара / Pair | ThaiExam, п.п. / pp | IC, п.п. / pp | TGAT, п.п. / pp |
|---|---|---|---|
| 1B | `________` | `________` | `________` |
| 3B | `________` | `________` | `________` |
| 70B | `________` | `________` | `________` |

### Подстановки и ход расчёта / Substitutions and working

Здесь можно записать расчёты в порядке ThaiExam, IC, TGAT.

Use this space to show your calculations in the order ThaiExam, IC, TGAT.

- 1B — `________________________________________________`
- 3B — `________________________________________________`
- 70B — `________________________________________________`

## 2. Вывод / Conclusion

Сформулируйте вывод в 2–3 предложениях. Приведите два числовых примера из разных пар моделей.

Write a conclusion in 2–3 sentences. Include two numerical examples from different model pairs.

`________________________________________________________`

`________________________________________________________`

`________________________________________________________`

## 3. Границы интерпретации / Limits of interpretation

Назовите два разных риска интерпретации опубликованных результатов. Объясните, как каждый из них может повлиять на выводы.

Identify two distinct risks when interpreting the published results. Explain how each could affect your conclusions.

**1.** `_________________________________________________`

`________________________________________________________`

**2.** `_________________________________________________`

`________________________________________________________`

**Конец ученического листа / End of learner worksheet**
