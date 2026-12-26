# Что было после завершения? / What happened after completion?

## Только преподавателю / Instructor only

Выдавайте только ученический лист. Ключ открыт. При предварительном доступе к ответам самостоятельность затронутой работы оценить нельзя.

Distribute only the learner worksheet. The answer key is public. Prior access to answers prevents independent assessment of the affected work.

Все записи вымышлены. Выводы ограничены данным журналом и правилами опыта.

All entries are fictional. Conclusions are limited to this log and the exercise rules.

## 1. От записей к флагам / From entries to flags

### 1.1–1.2. Два подсчёта / Two counts

| Подсчёт / Count | S | C | N | V | Всего / Total |
|---|---:|---:|---:|---:|---:|
| Доставки / Deliveries | 8 | 7 | 7 | 2 | 24 |
| Уникальные события / Unique events | 7 | 7 | 7 | 2 | 23 |

В A v1 запись `a1:S@10` доставлена дважды. Все поля совпадают. После удаления одной копии число S уменьшается на один.

In A v1, `a1:S@10` is delivered twice. All fields match. Removing one copy reduces the S count by one.

События a3 и a4 имеют разные ID. Оба остаются в подсчёте уникальных событий.

Events a3 and a4 have different IDs. Both remain in the unique event count.

### 1.3. Флаги / Flags

| Попытка / Attempt | Версия / Version | S | C | N |
|---|---|---:|---:|---:|
| A | v1 | 1 | 1 | 1 |
| B | v1 | 1 | 1 | 0 |
| C | v1 | 1 | 1 | 0 |
| C | v2 | 0 | 0 | 0 |
| D | v1 | 0 | 0 | 0 |
| E | v1 | 1 | 0 | 0 |
| F | v1 | 1 | 1 | 1 |
| G | v1 | 1 | 0 | 0 |
| H | v2 | 1 | 1 | 0 |

У попытки C завершение относится к v1, а ответ к v2. Объединять версии нельзя. В D нет S. В E есть только S.

For attempt C, completion belongs to v1 and the answer to v2. Versions cannot be combined. D lacks S. E contains only S.

### 1.4. Подтверждённые цепочки / Confirmed chains

| Пара / Pair | ID по времени / IDs in time order | Время / Times |
|---|---|---|
| A v1 | a1 → a2 → a3 | 10 < 20 < 30 |
| F v1 | f1 → f2 → f3 | 10 < 20 < 30 |

В A событие a4 тоже следует после завершения. Флаг N уже равен единице благодаря a3.

In A, event a4 also follows completion. The N flag already equals one because of a3.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за четыре числа доставок и итог. / 1 for all four delivery counts and the total.
- 1.2 — 1 за пять чисел уникальных событий и повтор a1. / 1 for all five unique event counts and identifying repeat a1.
- 1.3 — 1 за все 27 правильных флагов. / 1 for all 27 correct flags.
- 1.4 — 1 за обе пары и обе первые цепочки ID. / 1 for both pairs and both first qualifying ID chains.

## 2. Сравнение результатов / Comparing results

### 2.1–2.2. Итоги и доли / Totals and proportions

| Версия / Version | S | C | N | N/C |
|---|---:|---:|---:|---:|
| v1 | 6 | 4 | 2 | 2/4 = 50% |
| v2 | 1 | 1 | 0 | 0/1 = 0% |
| Всего / Total | 7 | 5 | 2 | 2/5 = 40% |

Простое среднее / Simple average — `(50% + 0%) / 2 = 25%`.

Общая доля / Overall proportion — `(2 + 0) / (4 + 1) = 40%`.

Знаменатели версий различаются. В общей доле каждая пара с зачтённым C имеет одинаковый вес. Простое среднее даёт одинаковый вес каждой версии.

The version denominators differ. The overall proportion gives equal weight to each pair earning C. The simple average gives equal weight to each version.

### 2.3. Показ и порядок / Display and order

- B. Ответ при 15 предшествует завершению при 20. Показ при 25 не даёт N. / The answer at 15 precedes completion at 20. The display at 25 earns no N.
- H. После завершения есть V, принятого ответа в журнале нет. / V follows completion and the log contains no accepted answer.
- F. Доставка начинается с f3, но время подтверждает `10 < 20 < 30`. Показ V необязателен. / Delivery begins with f3, but the times establish `10 < 20 < 30`. V is optional.
- G. Начало и завершение имеют время 10. Условие `10 < 10` ложно, поэтому C и N не зачтены. / Start and completion both have time 10. The condition `10 < 10` is false, so C and N earn no credit.

### 2.4. Независимые проверки / Independent controls

Каждый журнал начинается с базы X v1. Сырые количества S, C, N во всех четырёх журналах равны 1, 1, 1.

Each log starts from the X v1 base. Raw S, C, N counts equal 1, 1, 1 in all four logs.

| Журнал / Log | Сумма N / Total N | Обоснование / Reason |
|---|---:|---|
| 1 | 1 | Одна пара, 10 < 20 < 30. / One pair, 10 < 20 < 30. |
| 2 | 0 | Время C и N совпадает. / C and N have equal times. |
| 3 | 0 | Ответ принадлежит попытке Y. / The answer belongs to attempt Y. |
| 4 | 0 | Ответ принадлежит версии v2. / The answer belongs to version v2. |

Неравенство `N ≤ C ≤ S` необходимо для итогов флагов. Само по себе оно не проверяет принадлежность событий одной паре и строгий порядок времени. Даже ошибочный итог 1, 1, 1 в журнале 2 прошёл бы такую проверку.

The inequality `N ≤ C ≤ S` is necessary for flag totals. Alone it cannot check whether events belong to the same pair or occur in strict time order. Even an incorrect total of 1, 1, 1 for log 2 would pass that check.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за все девять сумм флагов. / 1 for all nine flag totals.
- 2.2 — 1 за три доли, среднее 25% и объяснение весов. / 1 for all three proportions, the 25% average and the explanation of weights.
- 2.3 — 1 за объяснение B, H, F, G и роли V. / 1 for explaining B, H, F, G and the role of V.
- 2.4 — 1 за четыре результата с причинами и ограничение неравенства. / 1 for all four results with reasons and the limitation of the inequality.

## 3. Проверка изменений / Testing changes

Каждая строка рассчитана независимо от исходных 24 доставок, 23 уникальных событий и сумм флагов 7, 5, 2.

Each row is calculated independently from the original 24 deliveries, 23 unique events and flag totals of 7, 5, 2.

### 3.1–3.3. Пять изменений / Five variations

| Вариант / Variation | ΔD | ΔU | S | C | N |
|---|---:|---:|---:|---:|---:|
| 3.1 A | 0 | 0 | 7 | 5 | 2 |
| 3.1 B | +1 | 0 | 7 | 5 | 2 |
| 3.2 | −1 | −1 | 7 | 5 | 2 |
| 3.3 A | 0 | 0 | 7 | 6 | 3 |
| 3.3 B | +1 | +1 | 7 | 5 | 3 |

**3.1 A.** Меняется только порядок доставки F. Время событий сохранено.

Only the delivery order for F changes. Event times are preserved.

**3.1 B.** Новая доставка a1 точно повторяет существующее событие. Уникальных событий и зачётов не прибавляется.

The additional delivery of a1 exactly repeats an existing event. It adds no unique event or credit.

**3.2.** После удаления a3 первую подходящую цепочку даёт `a1 → a2 → a4` при `10 < 20 < 40`.

After removing a3, the first qualifying chain is `a1 → a2 → a4` with `10 < 20 < 40`.

**3.3 A.** Замена времени g2 создаёт цепочку `10 < 11 < 20`. В G добавляются зачёты C и N. Число записей сохраняется.

Replacing the time of g2 creates the chain `10 < 11 < 20`. G gains credit for C and N. The entry count stays unchanged.

**3.3 B.** В B новая цепочка `b1 → b3 → b5` удовлетворяет `10 < 20 < 21`. Событие b2 остаётся слишком ранним.

In B, the new chain `b1 → b3 → b5` satisfies `10 < 20 < 21`. Event b2 remains too early.

### 3.4. Конфликт идентификатора / Identifier conflict

При замене остаётся одна запись g2. При одновременном присутствии двух записей один ID имеет два разных времени. Это конфликт полей. Правило удаления точных повторов его не разрешает.

A replacement leaves one g2 entry. When both entries coexist, one ID has two different times. This is a field conflict. The exact-repeat rule cannot resolve it.

Остановить расчёт затронутой пары и зависимых итогов. Отметить обе записи как спорные. Не выбирать время произвольно и не считать записи двумя независимыми событиями.

Pause calculation for the affected pair and dependent totals. Mark both entries as disputed. Do not choose a time arbitrarily or count the entries as two independent events.

Возобновить расчёт после получения однозначного исправления. Пока конфликт не разрешён, спорный итог остаётся неопределённым.

Resume calculation after receiving an unambiguous correction. Until the conflict is resolved, the disputed result remains undetermined.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за обе строки с дельтами, итогами и причинами. / 1 for both rows with changes, totals and reasons.
- 3.2 — 1 за дельты, итоги и оставшуюся цепочку через a4. / 1 for the changes, totals and remaining chain through a4.
- 3.3 — 1 за обе строки с дельтами, итогами и новыми цепочками. / 1 for both rows with changes, totals and new chains.
- 3.4 — 1 за распознавание конфликта, остановку зависимых расчётов и условие возобновления. / 1 for identifying the conflict, pausing dependent calculations and stating the condition for resuming.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Каждый полностью выполненный подпункт приносит один балл. Принимаются равнозначные объяснения.

Each fully completed subtask earns one point. Accept equivalent explanations.

Флаги показывают, какие цепочки подтверждены в учебном журнале. По ним нельзя устанавливать поведение реальных людей.

Flags show which chains are supported by the exercise log. They cannot establish the behaviour of real people.
