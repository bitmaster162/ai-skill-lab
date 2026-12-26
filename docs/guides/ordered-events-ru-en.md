# Что было после завершения? / What happened after completion?

## Лист ученика / Learner worksheet

В вымышленной игре с карточками проверьте, какие переходы подтверждает журнал. Все правила относятся только к этому опыту.

In a fictional card game, determine which transitions the log supports. All rules apply only to this exercise.

## Как читать журнал / Reading the log

| Этап / Stage | Значение / Meaning |
|---|---|
| S | Начато упражнение. / An exercise was started. |
| C | Засчитано завершение. / Completion was recorded. |
| N | Принят ответ на следующей карточке. / An answer on the next card was accepted. |
| V | Показана следующая карточка. / The next card was displayed. |

Запись `id:stage@t` содержит идентификатор события, этап и числовое время. Буква в первом столбце обозначает попытку. Попытка C и этап C имеют разные значения.

An entry `id:stage@t` contains an event identifier, a stage and a numeric time. The letter in the first column identifies the attempt. Attempt C and stage C have different meanings.

Различайте три способа подсчёта.

Distinguish three ways of counting.

1. Доставки — все полученные записи, включая повторы. / Deliveries include every received entry, including repeats.
2. Уникальные события — точные повторы одного ID со всеми одинаковыми полями учитываются один раз. Разные ID сохраняются отдельно. / Unique events count identical copies of one ID with all fields unchanged once. Different IDs remain separate.
3. Флаги — для каждой пары (попытка, версия) каждый этап S, C, N получает 0 или 1. / Flags give each stage S, C, N a value of 0 or 1 for each (attempt, version) pair.

В пределах отдельного журнала один ID обозначает одно логическое событие.

Within each separate log, one ID identifies one logical event.

### Правила зачёта / Credit rules

- S — существует S. / An S exists.
- C — существует цепочка S → C при `tS < tC`. / An S → C chain exists with `tS < tC`.
- N — существует цепочка S → C → N при `tS < tC < tN`. / An S → C → N chain exists with `tS < tC < tN`.

Все события цепочки принадлежат одной паре. Сравнивайте время только внутри неё. Порядок определяет t. Порядок доставки и ID не определяют время.

All events in a chain belong to one pair. Compare times only within that pair. The value t determines order. Delivery order and IDs do not determine time.

Шаги могут идти не подряд. Равное время не доказывает строгого порядка. V не даёт зачёта и не требуется для N. Повторение этапа не увеличивает флаг. Только первый подходящий N даёт зачёт.

Steps need not be consecutive. Equal times do not establish strict order. V earns no credit and is optional for N. Repeated stages cannot increase a flag. Only the first qualifying N earns credit.

Ноль означает, что в данном журнале нужная последовательность не подтверждена.

Zero means the required sequence is unconfirmed in this log.

## 1. От записей к флагам / From entries to flags

Исходный журнал дан в порядке доставки внутри каждой строки.

The original log shows deliveries in their received order within each row.

| Попытка / Attempt | Версия / Version | Доставки / Deliveries | S | C | N |
|---|---|---|---|---|---|
| A | v1 | `a1:S@10 a1:S@10 a2:C@20 a3:N@30 a4:N@40` | `__` | `__` | `__` |
| B | v1 | `b1:S@10 b2:N@15 b3:C@20 b4:V@25` | `__` | `__` | `__` |
| C | v1 | `c1:S@10 c2:C@20` | `__` | `__` | `__` |
| C | v2 | `c3:N@30` | `__` | `__` | `__` |
| D | v1 | `d1:C@20 d2:N@30` | `__` | `__` | `__` |
| E | v1 | `e1:S@10` | `__` | `__` | `__` |
| F | v1 | `f3:N@30 f1:S@10 f2:C@20` | `__` | `__` | `__` |
| G | v1 | `g1:S@10 g2:C@10 g3:N@20` | `__` | `__` | `__` |
| H | v2 | `h1:S@10 h2:C@20 h3:V@30` | `__` | `__` | `__` |

**1.1.** Подсчитайте доставки по типам и всего. / Count deliveries by type and in total.

**1.2.** Повторите подсчёт для уникальных событий. Укажите повторившийся ID. / Repeat the count for unique events. Identify the repeated ID.

| Подсчёт / Count | S | C | N | V | Всего / Total |
|---|---|---|---|---|---|
| Доставки / Deliveries | `__` | `__` | `__` | `__` | `__` |
| События / Unique events | `__` | `__` | `__` | `__` | `__` |

Повтор / Repeat — `________________________`

**1.3.** Заполните три столбца флагов для всех девяти пар в исходной таблице.

Complete the three flag columns for all nine pairs in the original table.

**1.4.** Назовите все пары с зачтённым N. Для каждой запишите цепочку ID, которая первой дала зачёт.

List every pair earning N. For each, write the chain of IDs that first earned credit.

`________________________________________________________`

`________________________________________________________`

## 2. Сравнение результатов / Comparing results

**2.1.** Сложите флаги по версиям и по всему журналу.

Sum the flags by version and across the entire log.

**2.2.** Рассчитайте долю N/C среди пар с зачтённым C для каждой версии и всего журнала. Вычислите простое среднее процентов двух версий и объясните, почему оно может отличаться от общей доли.

Calculate N/C among pairs earning C for each version and for the entire log. Calculate the simple average of the two version percentages and explain why it may differ from the overall proportion.

| Версия / Version | S | C | N | N/C |
|---|---|---|---|---|
| v1 | `__` | `__` | `__` | `______` |
| v2 | `__` | `__` | `__` | `______` |
| Всего / Total | `__` | `__` | `__` | `______` |

Объяснение / Explanation — `____________________________`

`________________________________________________________`

**2.3.** Сравните B и H. Какую роль играет V? Объясните результаты F и G с помощью времени событий.

Compare B and H. What role does V play? Explain the results for F and G using event times.

`________________________________________________________`

`________________________________________________________`

**2.4.** Рассмотрите четыре независимых коротких журнала. Каждый контроль начинается с одной и той же базы. Изменения затрагивают только одно поле события r.

Consider four independent short logs. Each control starts from the same base. Each change affects only one field of event r.

База / Base — X v1 `p:S@10 q:C@20 r:N@30`

| Журнал / Log | Изменение относительно базы / Change from base | Сумма флагов N / Total N flags |
|---|---|---|
| 1 | Без изменений / Unchanged | `__` |
| 2 | Время r равно 20 / Time of r is 20 | `__` |
| 3 | Попытка r равна Y / Attempt of r is Y | `__` |
| 4 | Версия r равна v2 / Version of r is v2 | `__` |

Объясните каждый результат. Почему проверки `N ≤ C ≤ S` самой по себе недостаточно?

Explain each result. Why is checking `N ≤ C ≤ S` alone insufficient?

`________________________________________________________`

`________________________________________________________`

## 3. Проверка изменений / Testing changes

Для каждого варианта заново берите исходный журнал из части 1. Изменения не накапливаются.

Start each variation from the original log in Part 1. Changes do not accumulate.

Запишите изменение числа доставок ΔD и уникальных событий ΔU относительно исходного журнала, затем новые суммы флагов S, C, N. Дайте короткую причину.

Record the changes in deliveries ΔD and unique events ΔU relative to the original log, then the new totals of flags S, C, N. Give a brief reason.

**3.1.** Отдельно проверьте два варианта. / Test two variations separately.

- A. Доставить записи F по возрастанию t. / Deliver the entries for F in increasing order of t.
- B. Ещё раз доставить неизменённое событие a1. / Deliver the unchanged event a1 once more.

**3.2.** Убрать a3, сохранив a4. / Remove a3 and keep a4.

**3.3.** Отдельно проверьте два варианта. / Test two variations separately.

- A. Заменить `g2:C@10` на `g2:C@11`. / Replace `g2:C@10` with `g2:C@11`.
- B. Добавить `b5:N@21` к B v1. / Add `b5:N@21` to B v1.

| Вариант / Variation | ΔD | ΔU | S | C | N | Причина / Reason |
|---|---|---|---|---|---|---|
| 3.1 A | `___` | `___` | `__` | `__` | `__` | `____________` |
| 3.1 B | `___` | `___` | `__` | `__` | `__` | `____________` |
| 3.2 | `___` | `___` | `__` | `__` | `__` | `____________` |
| 3.3 A | `___` | `___` | `__` | `__` | `__` | `____________` |
| 3.3 B | `___` | `___` | `__` | `__` | `__` | `____________` |

**3.4.** В журнале G v1 одновременно присутствуют `g2:C@10` и `g2:C@11`. Чем это отличается от замены в 3.3 A? Как поступить до расчёта спорного результата?

The log for G v1 contains both `g2:C@10` and `g2:C@11`. How does this differ from the replacement in 3.3 A? What should happen before calculating the disputed result?

`________________________________________________________`

`________________________________________________________`

**Конец ученического листа / End of learner worksheet**
