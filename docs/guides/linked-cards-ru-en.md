# Можно ли продолжить мозаику? / Can the mosaic continue?

## Лист ученика / Learner worksheet

В вымышленной игре считайте синие фишки одной мозаики. Поток обозначает мозаику, поколение — её текущий участок. Вершина — номер последней принятой карточки или снимка.

Track the blue tokens in one fictional mosaic. The stream identifies the mosaic, and the generation identifies the current section. The tip is the number of the last accepted card or snapshot.

## Правила / Rules

Состояние / State — поток, поколение, вершина, фишки, режим / stream, generation, tip, tokens, mode.

Начните с независимо проверенного полного снимка `A 1 10 8` в режиме OPEN. STOP приостанавливает продолжение.

Start from the independently verified full snapshot `A 1 10 8` in OPEN mode. STOP pauses the chain.

### Обычная карточка U / Ordinary card U

`U поток поколение номер предшественник изменение`

`U stream generation number predecessor change`

Предшественник — номер, на который ссылается новая карточка. Знак `?` означает отсутствие ссылки. Примените первое подходящее правило.

The predecessor is the number referenced by the new card. A `?` means no link is given. Apply the first matching rule.

| Решение / Decision | Правило / Rule |
|---|---|
| SKIP | Другой поток или поколение. Ничего не менять. / Different stream or generation. Change nothing. |
| WAIT | Своя U при STOP. Без изменений. / Matching U in STOP. No change. |
| ADD | В OPEN номер больше вершины и предшественник равен вершине. / In OPEN the number exceeds the tip and the predecessor equals the tip. |
| BREAK | Иначе перейти в STOP, сохранив вершину и фишки. / Otherwise enter STOP and keep the tip and tokens. |

При ADD замените вершину номером карточки и прибавьте изменение. Номера могут идти с пропусками. Карточки U не снимают STOP. Прежние карточки автоматически не пересматриваются.

On ADD, set the tip to the card number and add the change. Gaps in numbering are allowed. U cards cannot clear STOP. No earlier card is reconsidered automatically.

### Карточка нового участка R / New section card R

`R поток поколение номер фишки`

`R stream generation number tokens`

Независимо проверенные полные снимки / Independently verified complete snapshots

| Поток / Stream | Поколение / Generation | Номер / Number | Фишки / Tokens |
|---|---:|---:|---:|
| A | 1 | 10 | 8 |
| A | 2 | 4 | 12 |
| B | 2 | 4 | 12 |

Таблица сама ничего не меняет. Только явная R может начать новый участок. В любом режиме для RESET нужны все три условия.

The table alone changes nothing. Only an explicit R can start a new section. In either mode RESET requires all three conditions.

- Все четыре поля R точно совпадают с одной строкой таблицы. / All four fields of R exactly match one table row.
- Поток совпадает с текущим. / The stream matches the current stream.
- Поколение строго больше текущего. / The generation is strictly greater than the current generation.

RESET заменяет все значения снимком и устанавливает OPEN. Вершина может уменьшиться. При нарушении любого условия ставьте HOLD без изменений.

RESET replaces the entire state with the snapshot and sets OPEN. The tip may decrease. If any condition fails, record HOLD and change nothing.

## 1. Одна цепочка / One chain

Начните с `A 1 10 8 OPEN` и читайте сверху вниз. / Start at `A 1 10 8 OPEN` and read downwards.

**1.1.** Запишите решение для каждой карточки. / Record the decision for each card.

**1.2.** Заполните четыре последних столбца состоянием после каждого шага.

Complete the last four columns with the state after each step.

| Шаг / Step | Карточка / Card | Решение / Decision | Поколение / Generation | Вершина / Tip | Фишки / Tokens | Режим / Mode |
|---|---|---|---|---|---|---|
| 1 | `U A 1 14 10 +3` | `__` | `_` | `__` | `__` | `__` |
| 2 | `U B 1 16 14 +9` | `__` | `_` | `__` | `__` | `__` |
| 3 | `U A 1 21 14 -2` | `__` | `_` | `__` | `__` | `__` |
| 4 | `U A 2 23 21 +7` | `__` | `_` | `__` | `__` | `__` |
| 5 | `U A 1 22 20 +4` | `__` | `_` | `__` | `__` | `__` |
| 6 | `U A 1 30 21 +6` | `__` | `_` | `__` | `__` | `__` |
| 7 | `R A 2 4 13` | `__` | `_` | `__` | `__` | `__` |
| 8 | `R B 2 4 12` | `__` | `_` | `__` | `__` | `__` |
| 9 | `R A 2 4 12` | `__` | `_` | `__` | `__` | `__` |
| 10 | `U A 1 15 4 +8` | `__` | `_` | `__` | `__` | `__` |
| 11 | `U A 2 12 4 -5` | `__` | `_` | `__` | `__` | `__` |
| 12 | `U A 2 19 12 +2` | `__` | `_` | `__` | `__` | `__` |

**1.3.** Найдите и объясните первый BREAK. Почему не помогают следующие три карты? Доказывает ли новый снимок старую связь?

Find and explain the first BREAK. Why do the next three cards fail to help? Does the new snapshot prove the old link?

`__________`

**1.4.** Укажите шаг RESET, оба расчёта фишек до и после него и полное конечное состояние.

Give the RESET step, token calculations before and after it, and the full final state.

`__________`

## 2. Достаточно ли прибавить единицу? / Is adding one enough?

Каждая строка начинается с `A 1 10 8 OPEN`. X даёт 1, если номер равен вершине плюс 1, иначе 0. Другие поля X игнорирует.

Each row starts at `A 1 10 8 OPEN`. X gives 1 if the number equals the tip plus one, otherwise 0. It ignores all other fields.

| Класс / Class | X | Строгое решение / Strict decision |
|---|---:|---|
| TP | 1 | ADD |
| FP | 1 | Любое кроме ADD / Anything except ADD |
| FN | 0 | ADD |
| TN | 0 | Любое кроме ADD / Anything except ADD |

**2.1.** Запишите строгое решение словом. / Write the strict decision as a word.

**2.2.** Заполните X и класс каждой строки. / Complete X and the class for each row.

| Метка / Label | Карточка / Card | Строгое решение / Strict decision | X | Класс / Class |
|---|---|---|---|---|
| a | `U A 1 11 10 +2` | `__` | `_` | `__` |
| b | `U A 1 17 10 +2` | `__` | `_` | `__` |
| c | `U A 1 11 9 +2` | `__` | `_` | `__` |
| d | `U B 1 11 10 +2` | `__` | `_` | `__` |
| e | `U A 2 11 10 +2` | `__` | `_` | `__` |
| f | `U A 1 10 10 +2` | `__` | `_` | `__` |
| g | `U A 1 9 10 +2` | `__` | `_` | `__` |

**2.3.** Подсчитайте классы, число ADD и число единиц X. Проверьте общее число испытаний.

Count each class, the ADD decisions and the ones in X. Check the total number of trials.

TP `__` · FP `__` · FN `__` · TN `__`

ADD `__` · X = 1 `__` · Всего / Total `__`

**2.4.** Объясните каждое расхождение X со строгим решением о приёме.

Explain each discrepancy between X and strict acceptance.

Отдельно от a–g начните с исходного снимка. У карты `U A 1 11 ? +2` предшественник не указан. Можно ли его установить по номеру? Укажите решение, вершину, число фишек и режим.

Outside the a–g tally, start from the initial snapshot. Card `U A 1 11 ? +2` has no stated predecessor. Can you infer one? Give the decision, tip, token count and mode.

`__________`

## 3. Новая точка начала / A new starting point

Каждая строка начинается с `A 1 21 9 STOP`. Прочерк — нет R, решение NONE. После R или прочерка всегда идёт `U A 2 9 4 -2`.

Each row starts at `A 1 21 9 STOP`. A dash means no R, decision NONE. After R or the dash, always read `U A 2 9 4 -2`.

**3.1.** Запишите оба решения по порядку. / Record both decisions in order.

**3.2.** Заполните последние четыре столбца состоянием после U.

Complete the last four columns with the state after U.

| Метка / Label | R / — | Решение R / R decision | Решение U / U decision | Поколение / Generation | Вершина / Tip | Фишки / Tokens | Режим / Mode |
|---|---|---|---|---|---|---|---|
| a | — | `__` | `__` | `_` | `__` | `__` | `__` |
| b | `R A 2 4 13` | `__` | `__` | `_` | `__` | `__` | `__` |
| c | `R B 2 4 12` | `__` | `__` | `_` | `__` | `__` | `__` |
| d | `R A 1 10 8` | `__` | `__` | `_` | `__` | `__` | `__` |
| e | `R A 2 4 12` | `__` | `__` | `_` | `__` | `__` | `__` |
| f | `R A 3 4 12` | `__` | `__` | `_` | `__` | `__` | `__` |
| g | `R A 2 5 12` | `__` | `__` | `_` | `__` | `__` | `__` |

**3.3.** Объясните все семь первых решений. Достаточно ли ссылки на снимок? Сравните требования к потоку и поколению для U и R. Когда допустим скачок номера?

Explain all seven first decisions. Is a snapshot reference sufficient? Compare stream and generation rules for U and R. When may numbers jump?

`__________`

**3.4.** Оба пути начинаются с `A 1 21 9 OPEN`. Запишите решения и полные состояния на каждом шаге. Можно ли восстановить прошлое по итогу? Почему?

Both paths start at `A 1 21 9 OPEN`. Record each decision and full state. Can the final state reveal the earlier path? Why?

| Шаг / Step | Путь I / Path I | Путь II / Path II |
|---|---|---|
| 1 | `U A 1 22 20 +4` | `U A 1 22 21 +4` |
| 2 | `R A 2 4 12` | `R A 2 4 12` |
| 3 | `U A 2 12 4 -5` | `U A 2 12 4 -5` |

| Шаг / Step | I | II |
|---|---|---|
| 1 | `__________` | `__________` |
| 2 | `__________` | `__________` |
| 3 | `__________` | `__________` |

`__________`

**Конец ученического листа / End of learner worksheet**
