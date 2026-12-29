# Одинаковая точность, разные вероятности / Same accuracy, different probabilities

## Лист ученика / Learner worksheet

**20 минут · Для взрослых · Бумага или калькулятор**

**20 minutes · Adults · Paper or calculator**

Два помощника ИИ предсказывают тему заявки в вымышленном магазине. Руководитель говорит, что их прогнозы одинаково хороши, потому что для каждой заявки они выбирают одну и ту же тему с вероятностью 60%. Проверьте этот вывод. Подготовьте расчёт и короткую записку руководителю.

Two AI assistants predict the topic of each ticket in a fictional shop. A manager says their forecasts are equally good because they assign 60% to the same top choice on each ticket. Check that claim. Prepare your calculations and a short note to the manager.

### 1. Две таблицы / Two tables

Каждая заявка получает одну проверенную метку. D — доставка, E — обмен, S — наличие товара. В каждой тройке вероятности указаны в порядке **D, E, S**. Все числа вымышлены. Точка разделяет целую и дробную части.

Each ticket has one verified label. D means delivery, E means exchange and S means stock availability. Each triple lists probabilities in **D, E, S** order. All data are fictional. Both versions use a decimal point.

| ID | A · D, E, S | B · D, E, S |
|---|---|---|
| T1 | 0.6, 0.1, 0.3 | 0.6, 0.3, 0.1 |
| T2 | 0.3, 0.6, 0.1 | 0.1, 0.6, 0.3 |
| T3 | 0.6, 0.3, 0.1 | 0.6, 0.1, 0.3 |
| T4 | 0.1, 0.6, 0.3 | 0.3, 0.6, 0.1 |

| ID | Проверенная тема / Verified topic |
|---|---|
| T3 | S |
| T1 | D |
| T4 | D |
| T2 | E |

### 2. Как сравнивать / How to compare

Для сравнения используйте **все три вероятности**. Основная мера — средняя ошибка Брайера по одним и тем же четырём заявкам. Меньше значит лучше. Отдельно укажите, сколько раз самая вероятная тема оказалась верной.

For this comparison, score **all three probabilities**. The primary measure is the mean Brier loss on the same four tickets. Lower is better. Report separately how often the most likely topic was correct.

1. Сопоставьте заявки по ID. Проверьте, что каждому ID соответствует ровно одна строка в каждой таблице. Каждая вероятность лежит от 0 до 1, сумма каждой тройки равна 1. При нарушении укажите причину и приостановите сравнение четырёх заявок.

   Match tickets by ID. Each ID must occur exactly once in each table. Each probability must be between 0 and 1, and each triple must sum to 1. If a check fails, explain why and pause the four-ticket comparison.
2. Поставьте 1 на место проверенной темы и 0 на остальные места. Например, E даёт (0, 1, 0). Для каждого помощника сложите квадраты трёх разностей.

   Put 1 in the verified topic’s position and 0 elsewhere. For example, E gives (0, 1, 0). For each assistant, sum the three squared differences.

   **L = (pD − yD)² + (pE − yE)² + (pS − yS)²**

3. Найдите среднюю ошибку каждого помощника. Зафиксируйте A как базу. При положительной ошибке A посчитайте относительное снижение ошибки у B по формуле ниже. Округлите только итоговый процент до сотых.

   Average each assistant’s losses. Use A as the reference. If A’s mean loss is positive, calculate B’s relative loss reduction using the formula below. Round only the final percentage to two decimal places.

   **100 × (1 − mean L(B) / mean L(A)) %**

| ID | Факт / Actual | Выбор A / A pick | Выбор B / B pick | L(A) | L(B) |
|---|---|---|---|---|---|
| T1 | ___ | ___ | ___ | ___ | ___ |
| T2 | ___ | ___ | ___ | ___ | ___ |
| T3 | ___ | ___ | ___ | ___ | ___ |
| T4 | ___ | ___ | ___ | ___ | ___ |

Верно / Correct · A ___ / 4 · B ___ / 4

Средняя ошибка / Mean loss · A ___ · B ___

Относительное снижение / Relative reduction ___ %

### 3. Проверка вывода / Challenge the conclusion

- Коллега совместил первые строки таблиц, затем вторые и так далее, игнорируя ID. Какие две средние ошибки он получит? Как изменится вывод?

  A colleague paired the first row of one table with the first row of the other and continued by position, ignoring IDs. What two mean losses would they get? How would that change the conclusion?
- В отдельном варианте измените только проверенную тему T4 на S. Пересчитайте обе средние и относительное снижение. Сохраните исходный ответ отдельно.

  In a separate scenario, change only T4’s verified topic to S. Recalculate both means and the relative reduction. Keep your original answer separate.
- Что можно сообщить, если пропала метка T4? А если в другом наборе все четыре метки известны, но средняя ошибка A равна нулю?

  What can you report if T4’s label is missing? What if another dataset has all four labels but A’s mean loss is zero?

**Записка руководителю / Note to the manager**

В двух предложениях сравните выбор темы и качество прогнозов по исходным четырём заявкам. Укажите одно ограничение вывода.

In two sentences, compare the topic choices and forecast quality on the original four tickets. State one limit on your conclusion.

`_______________________________________________________________`

`_______________________________________________________________`
