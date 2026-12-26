# AI Skill Lab · Не убирайте незавершённые попытки из знаменателя / Do not drop incomplete attempts from the denominator

## Русский

При небольшой учебной проверке заранее задайте критерий принятого результата и запишите каждую начатую попытку. Отдельно отмечайте принятый ответ, проверенный, но неверный ответ и попытку без результата (например, истекло время). Успех нельзя приписать попытке без наблюдаемого ответа.

Учебная таблица, все числа вымышлены:

| Способ | Начато | Проверяемый ответ | Принято | Без ответа |
|---|---:|---:|---:|---:|
| A | 8 | 6 | 5 | 2 |
| B | 8 | 8 | 6 | 0 |

По всем попыткам A: 5/8 = 62,5%, B: 6/8 = 75%. Если считать только проверяемые ответы, A: 5/6 ≈ 83,3%, B: 6/8 = 75%. Порядок долей изменился: эти два показателя отвечают на разные вопросы. Укажите оба, не скрывая две незавершённые попытки.

Если для A подтверждены 8 начатых попыток и 5 принятых ответов, доля 5/8 известна и без списка заданий. Для попарного сравнения нужно знать, какие результаты A и B относятся к одному заданию. А если сохранились только 6 проверяемых ответов A, из которых 5 приняты? Сообщите 5/6 среди этих ответов. Пока неизвестно, сколько попыток начато, не ставьте ноль в графе «Без ответа». Доля по всем попыткам неизвестна.

**Если те же восемь заданий проходят оба способа:** сопоставьте результаты по ID каждого задания. Для заранее заданного итогового критерия «принятый ответ в пределах лимита» возможны четыре исхода: оба приняты, только A, только B, ни один. Одним и тем же итогам 5/8 и 6/8 соответствуют, например, распределения (5, 0, 1, 2) и (3, 2, 3, 0). В первом нет потерь A→B, во втором B теряет два принятых A задания и выигрывает три других. Один общий процент скрывает это различие. Статусы «неверно» и «без ответа» сохраняйте отдельно; не приписывайте им одинаковую точность. Для статистической проверки различающихся двоичных пар существует [критерий Мак-Немара](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mcnemar.htm), который предполагает независимость пар. По одним итоговым долям таблицу пар восстановить нельзя; эти восемь вымышленных заданий не доказывают реальное научное преимущество.

Это упражнение на чтение чисел, а не сравнение реальных инструментов. Для реального сопоставления нужны одинаковые условия и критерии, новый независимый набор и полные записи. Симуляцию нельзя объединять с наблюдаемым тестом как одно измерение.

## English

Before a small learning evaluation, define the acceptance criterion and record every started attempt. Distinguish an accepted answer, an evaluable but incorrect answer, and an attempt with no output (for example, a timeout). An attempt without an observed answer cannot be credited as a success.

Fictional exercise, all figures invented:

| Method | Started | Evaluable answers | Accepted | No answer |
|---|---:|---:|---:|---:|
| A | 8 | 6 | 5 | 2 |
| B | 8 | 8 | 6 | 0 |

Across all attempts, A: 5/8 = 62.5%; B: 6/8 = 75%. Across evaluable answers alone, A: 5/6 ≈ 83.3%; B: 6/8 = 75%. The order reverses because the denominators answer different questions. Report both without hiding the two incomplete attempts.

If the totals for A confirm 8 starts and 5 accepted answers, you can report 5/8 even without a task list. A paired comparison requires knowing which results from A and B belong to the same task. What if the only records left for A are 6 evaluable answers, 5 of them accepted? Report 5/6 among those answers. If the number of starts is unknown, do not enter zero in the “No answer” column. The rate across all attempts is unknown.

**If both methods use the same eight tasks:** pair outcomes by task ID. For the prespecified operational endpoint “accepted answer within the limit,” four outcomes are possible: both accepted, A only, B only, neither. The same margins 5/8 and 6/8 admit, for example, counts (5, 0, 1, 2) and (3, 2, 3, 0). The first has no A-to-B losses; in the second B loses two tasks previously accepted by A and gains three others. One aggregate rate hides that difference. Retain incorrect-answer and no-answer categories separately; do not treat them as equal measures of answer accuracy. The [McNemar test](https://www.itl.nist.gov/div898/software/dataplot/refman1/auxillar/mcnemar.htm) examines discordant binary pairs and assumes independence between pairs. Marginal rates alone cannot reconstruct the paired counts; these eight fictional tasks do not establish a real scientific advantage.

This is a numeracy exercise, not a comparison of actual tools. A real comparison needs matched conditions and criteria, a new independent set and complete records. Do not combine simulations with observed test outcomes as one measurement.
