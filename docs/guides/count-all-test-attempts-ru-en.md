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

**Достаточно ли двух итогов?** В вымышленном упражнении одни и те же 12 карточек разложили по папкам двумя способами. По ключу доля верных ответов у первого способа — 4/12, у второго — 10/12. Все ответы проверены. Сколько карточек могли попасть в нужную папку обоими способами? Можно ли по итогам назвать одно точное значение p?

<details>
<summary>Ключ для преподавателя и самопроверки</summary>

Пусть k — число карточек, верно разложенных обоими способами. Минимум равен 4 + 10 − 12 = 2, максимум равен 4.

| k | Только первый | Только второй | Ни один | Точное двустороннее p |
|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 0 | 112/1024 = 0,109375 |
| 3 | 1 | 7 | 1 | 18/256 = 0,0703125 |
| 4 | 0 | 6 | 2 | 2/64 = 0,03125 |

Для критерия Мак-Немара сложите числа из двух столбцов «только», чтобы получить n. Меньшее из них обозначьте m. Предположим, что пары результатов разных карточек независимы. При нулевой гипотезе оба направления расхождения равновероятны. Для X с биномиальным распределением (n, 1/2) считаем p = min(1, 2 × P(X ≤ m)).

Чтобы выбрать строку, сопоставьте результаты по номеру каждой карточки. Оба итога совпадают во всех трёх строках. Значение p не объясняет причину различия.

</details>

### Что упускает проверка одной карточки?

Перед вами четыре независимых состояния вымышленного журнала. A, B и C — карточки. В списке черновиков только начатые и ещё не завершённые карточки. Прочерк означает пустой список или отсутствие выгрузки.

Если для начатой попытки нет записи или в ней пропущено обязательное поле, оставьте попытку в знаменателе. Для каждой проверки, которой не хватает данных, укажите `UNKNOWN` и отложите решение (`HOLD`) до уточнения. Не подставляйте прочерк, ноль или «нет».

| Случай | Открыта | Черновики | Завершены | Версия журнала | Версия выгрузки |
|---|---|---|---|---|---|
| 1 | B | A | — | 1 | — |
| 2 | B | — | A | 2 | 2 |
| 3 | C | — | A, B | 3 | 2 |
| 4 | C | — | B | 2 | 2 |

Для первой проверки отметьте «да», если открытой карточки нет в списке черновиков. Для второй — если весь список пуст. По правилам упражнения выгрузка актуальна, если список пуст и версии совпадают. Перейти к проверке навыка в новой ситуации можно, если список пуст и завершена именно карточка A. Для каждой проверки посчитайте долю «да» по всем четырём случаям.

<details>
<summary>Сверьте ответы и сравните последние два столбца</summary>

| Случай | Открытой карточки нет в черновиках | Список пуст | Выгрузка актуальна | Допуск к проверке переноса |
|---|---|---|---|---|
| 1 | Да | Нет | Нет | Нет |
| 2 | Да | Да | Да | Да |
| 3 | Да | Да | Нет | Да |
| 4 | Да | Да | Да | Нет |
| Доля «да» | 4/4 | 3/4 | 2/4 | 2/4 |

В случае 1 проверка открытой карточки B упускает черновик A. В случае 3 выгрузка устарела, но A завершена. В случае 4 выгрузка актуальна, но завершена только B. В последних двух столбцах по 2/4 ответов «да». Для выгрузки это случаи 2 и 4, для допуска к проверке переноса — 2 и 3. Сам навык здесь не оценивали.

</details>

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

**Are two totals enough?** In a fictional exercise, two methods sort the same 12 cards into folders. The answer key shows that the first method sorted 4/12 correctly and the second sorted 10/12 correctly. All answers were checked. How many cards could both methods have sorted correctly? Can the totals give a single exact p-value?

<details>
<summary>Answer key for teachers and self-checks</summary>

Let k count cards both methods got right. The minimum is 4 + 10 − 12 = 2 and the maximum is 4.

| k | First only | Second only | Neither | Exact two-sided p |
|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 0 | 112/1024 = 0.109375 |
| 3 | 1 | 7 | 1 | 18/256 = 0.0703125 |
| 4 | 0 | 6 | 2 | 2/64 = 0.03125 |

For McNemar’s test, add the counts in the two “only” columns to get n. Let m be the smaller count. Assume that pairs of results are independent across cards. Under the null hypothesis, the two directions of disagreement are equally likely. For X with a binomial distribution (n, 1/2), compute p = min(1, 2 × P(X ≤ m)).

Match results by card ID to choose a row. The totals alone fit all three rows. The p-value does not explain what caused the difference.

</details>

### What does a single-card check miss?

Consider four independent snapshots of a fictional log. A, B and C are cards. The drafts column lists only cards that were started and remain unfinished. A dash means an empty list or no export.

If a started attempt is missing from the log or its record lacks a required field, keep the attempt in the denominator. Mark each affected check `UNKNOWN` and defer the decision (`HOLD`) until you verify the data. Never fill the gap with a dash, zero or “no”.

| Case | Open card | Drafts | Completed | Log version | Export version |
|---|---|---|---|---|---|
| 1 | B | A | — | 1 | — |
| 2 | B | — | A | 2 | 2 |
| 3 | C | — | A, B | 3 | 2 |
| 4 | C | — | B | 2 | 2 |

For the first check, mark “yes” if the open card is absent from the drafts list. For the second, mark “yes” if the entire list is empty. In this exercise, an export is current if the list is empty and the versions match. You can try the skill in a new context if the list is empty and card A is complete. For each check, calculate the share of “yes” answers across all four cases.

<details>
<summary>Check your answers and compare the last two columns</summary>

| Case | Open card absent from drafts | List empty | Export current | Eligible for the transfer task |
|---|---|---|---|---|
| 1 | Yes | No | No | No |
| 2 | Yes | Yes | Yes | Yes |
| 3 | Yes | Yes | No | Yes |
| 4 | Yes | Yes | Yes | No |
| Share of “yes” | 4/4 | 3/4 | 2/4 | 2/4 |

In case 1, checking only the open card B misses the draft on A. In case 3 the export is stale, but A is complete. In case 4 the export is current, but only B is complete. The last two columns each have 2/4 “yes” answers. Cases 2 and 4 have a current export. Cases 2 and 3 qualify for the transfer task. The skill itself was not assessed.

</details>

This is a numeracy exercise, not a comparison of actual tools. A real comparison needs matched conditions and criteria, a new independent set and complete records. Do not combine simulations with observed test outcomes as one measurement.
