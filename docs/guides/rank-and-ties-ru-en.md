# Когда первое место делят двое / When first place is shared

## Лист ученика / Learner worksheet

**Цель.** Проверить утверждение «MRR 0.97 означает 97% верных одиночных ответов».

**Goal.** Evaluate the claim “An MRR of 0.97 means that 97% of single-answer selections are correct.”

## Как читать метрики / Reading the metrics

- **Ранг / Rank.** `r = 1 + число кандидатов со строго большим сходством`. / `r = 1 + the number of candidates with strictly higher similarity`.
- **MRR.** Среднее значение `1/r` для верного кандидата по всем запросам. / The mean of `1/r` for the correct candidate across queries.
- **MPP.** Средняя вероятность верного кандидата после z-нормировки сходств и применения softmax. / The mean probability assigned to the correct candidate after z-score normalization of similarities and softmax.

Различайте долю запросов с рангом 1, долю запросов с единственным верным максимумом и точность выбора одного ответа по заданному правилу.

Distinguish the share of rank-1 results, the share of unique correct maxima and single-answer accuracy under a specified selection rule.

В упражнении у каждого запроса один верный кандидат. Десятичный разделитель — точка.

Each query has one correct candidate. A decimal point is used throughout.

## 1. Два набора рангов / Two sets of ranks

Вымышленные запросы без одинаковых значений сходства.

Fictional queries with no tied similarity scores.

- A = `[1, 1, 1, 4, 4]`
- B = `[1, 1, 2, 2, 2]`

Вычислите MRR и долю первых мест для каждого набора.

Calculate MRR and the rank-1 share for each set.

| Набор / Set | MRR | Доля ранга 1 / Rank-1 share |
|---|---|---|
| A | `________` | `________` |
| B | `________` | `________` |

Ход расчёта / Working

- A — `________________________________________________`
- B — `________________________________________________`

## 2. Выбор одного кандидата / Selecting one candidate

| Кандидат / Candidate | X | Y | Z |
|---|---|---|---|
| Сходство / Similarity | 2 | 2 | 0 |

Верен X. Порядок кандидатов — X, Y, Z.

X is correct. The candidate order is X, Y, Z.

- Ранг X / Rank of X — `________`
- Является ли X единственным максимумом? / Is X the unique maximum? — `________`
- Выбор первого максимума и его правильность / First maximum selected and whether it is correct — `________`
- Выбор последнего максимума и его правильность / Last maximum selected and whether it is correct — `________`

Объяснение / Explanation — `________________________________`

## 3. Опубликованные показатели / Published metrics

Orthogonal Procrustes · Llama-IT layer 19 · Gemma Scope

Значения округлены до сотых для упражнения.

Values are rounded to the nearest hundredth for this exercise.

| Gemma Scope | MRR | MPP |
|---|---:|---:|
| 16k | 0.97 | 0.92 |
| 65k | 0.97 | 0.94 |

Напишите краткую подпись к таблице. Укажите, что измеряют MRR и MPP, и сравните две конфигурации. Обоснуйте оценку исходного утверждения и укажите одно ограничение своего вывода.

Write a short caption for the table. Explain what MRR and MPP measure and compare the two configurations. Justify your assessment of the opening claim and state one limitation of your conclusion.

Подпись / Caption — `_____________________________________`

Вывод / Verdict — `_______________________________________`

Ограничение / Limitation — `________________________________`

## ★ Дополнительная задача / Bonus challenge

Получите нижние границы доли ранга 1 и доли единственных верных максимумов для каждой строки. Учтите округление, равные веса запросов и ненулевой разброс сходств.

Derive lower bounds on the rank-1 share and the share of unique correct maxima for each row. Account for rounding, equal query weights and nonzero variation in similarity scores.

Если вне некоторого события вклад в среднее не превышает 1/2, а внутри не превышает 1, каково наибольшее возможное среднее при заданной доле события?

If the contribution to a mean is at most 1/2 outside an event and at most 1 inside it, what is the largest possible mean for a given event share?

Ход расчёта / Working — `_________________________________`

| Gemma Scope | Ранг 1 / Rank 1 | Единственный верный максимум / Unique correct maximum |
|---|---|---|
| 16k | `________` | `________` |
| 65k | `________` | `________` |

Источник опубликованных показателей / Source of published metrics — [arXiv:2510.27413v2, Table 2, Appendix A.6.1–A.6.2](https://arxiv.org/html/2510.27413v2).

**Конец ученического листа / End of learner worksheet**
