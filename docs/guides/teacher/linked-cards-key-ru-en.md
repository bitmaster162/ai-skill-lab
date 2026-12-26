# Можно ли продолжить мозаику? / Can the mosaic continue?

## Только преподавателю / Instructor only

Раздайте только лист ученика. Ключ открыт. Просмотр ответов заранее исключает независимую оценку.

Hand out only the worksheet. The key is public. Seeing answers first prevents independent assessment.

## 1. Одна цепочка / One chain

### 1.1–1.2. Решения и состояния / Decisions and states

Начало / Start — `A 1 10 8 OPEN`

| Шаг / Step | Карточка / Card | Решение / Decision | Поколение / Generation | Вершина / Tip | Фишки / Tokens | Режим / Mode |
|---|---|---|---:|---:|---:|---|
| 1 | `U A 1 14 10 +3` | ADD | 1 | 14 | 11 | OPEN |
| 2 | `U B 1 16 14 +9` | SKIP | 1 | 14 | 11 | OPEN |
| 3 | `U A 1 21 14 -2` | ADD | 1 | 21 | 9 | OPEN |
| 4 | `U A 2 23 21 +7` | SKIP | 1 | 21 | 9 | OPEN |
| 5 | `U A 1 22 20 +4` | BREAK | 1 | 21 | 9 | STOP |
| 6 | `U A 1 30 21 +6` | WAIT | 1 | 21 | 9 | STOP |
| 7 | `R A 2 4 13` | HOLD | 1 | 21 | 9 | STOP |
| 8 | `R B 2 4 12` | HOLD | 1 | 21 | 9 | STOP |
| 9 | `R A 2 4 12` | RESET | 2 | 4 | 12 | OPEN |
| 10 | `U A 1 15 4 +8` | SKIP | 2 | 4 | 12 | OPEN |
| 11 | `U A 2 12 4 -5` | ADD | 2 | 12 | 7 | OPEN |
| 12 | `U A 2 19 12 +2` | ADD | 2 | 19 | 9 | OPEN |

### 1.3. Разрыв / Break

На шаге 5 карточка 22 ссылается на 20 вместо 21. Шаг 6 не снимает STOP. В 7 указано 13 вместо 12, в 8 указан поток B. Снимок на шаге 9 открывает новый участок, но не доказывает прежнюю связь.

At step 5, card 22 names 20 instead of 21. Step 6 cannot clear STOP. Step 7 gives 13 instead of 12. Step 8 names stream B. The snapshot at step 9 opens a new section without proving the earlier link.

### 1.4. Фишки / Tokens

- До RESET / Before RESET — `8 + 3 − 2 = 9`
- Шаг 9 / Step 9 — `12`
- После RESET / After RESET — `12 − 5 + 2 = 9`

Конечное состояние / Final state — **`A 2 19 9 OPEN`**

Два итога по 9 не доказывают непрерывность. / Two totals of 9 do not prove continuity.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за 12 решений. / 1 for all 12 decisions.
- 1.2 — 1 за состояния после всех шагов. / 1 for all resulting states.
- 1.3 — 1 за разрыв, причины шагов 6–8 и вывод о прежней связи. / 1 for the break, reasons for steps 6–8 and the limit on inferring the old link.
- 1.4 — 1 за шаг RESET, оба расчёта и конечное состояние. / 1 for the RESET step, both calculations and final state.

## 2. Достаточно ли прибавить единицу? / Is adding one enough?

### 2.1–2.2. Независимые испытания / Independent trials

| Метка / Label | Карточка / Card | Строгое решение / Strict decision | X | Класс / Class |
|---|---|---|---:|---|
| a | `U A 1 11 10 +2` | ADD | 1 | TP |
| b | `U A 1 17 10 +2` | ADD | 0 | FN |
| c | `U A 1 11 9 +2` | BREAK | 1 | FP |
| d | `U B 1 11 10 +2` | SKIP | 1 | FP |
| e | `U A 2 11 10 +2` | SKIP | 1 | FP |
| f | `U A 1 10 10 +2` | BREAK | 0 | TN |
| g | `U A 1 9 10 +2` | BREAK | 0 | TN |

### 2.3. Итоги / Totals

- TP = 1 · FP = 3 · FN = 1 · TN = 2
- ADD — `1 + 1 = 2`
- X = 1 — `1 + 3 = 4`
- Всего / Total — `1 + 3 + 1 + 2 = 7`

### 2.4. Что упускает X / What X misses

В b номер 17 ссылается на 10, скачок допустим. В c ссылка ведёт к 9, в d другой поток, в e другое поколение. Во всех трёх номер 11 вводит X в заблуждение.

In b, 17 names 10, so the jump is valid. In c the link points to 9, d has a different stream and e a different generation. Number 11 misleads X in all three.

У `U A 1 11 ? +2` нет ссылки. Соседний номер не доказывает связь с 10. Итог — BREAK, вершина 10, фишек 8, STOP.

Card `U A 1 11 ? +2` lacks a link. Consecutive numbering cannot prove a link to 10. The result is BREAK, tip 10, 8 tokens, STOP.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за семь строгих решений. / 1 for seven strict decisions.
- 2.2 — 1 за семь значений X и классов. / 1 for seven X values and classifications.
- 2.3 — 1 за все числа и проверку суммы. / 1 for all counts and the total check.

- 2.4 — 1 за четыре объяснения и решение для отсутствующей ссылки с состоянием. / 1 for four explanations and the missing-link decision and state.

## 3. Новая точка начала / A new starting point

### 3.1–3.2. Решения и состояния / Decisions and states

Начало / Start — `A 1 21 9 STOP`

Следующая карточка / Next card — `U A 2 9 4 -2`

| Метка / Label | R / — | Решение R / R decision | Решение U / U decision | Поколение / Generation | Вершина / Tip | Фишки / Tokens | Режим / Mode |
|---|---|---|---|---:|---:|---:|---|
| a | — | NONE | SKIP | 1 | 21 | 9 | STOP |
| b | `R A 2 4 13` | HOLD | SKIP | 1 | 21 | 9 | STOP |
| c | `R B 2 4 12` | HOLD | SKIP | 1 | 21 | 9 | STOP |
| d | `R A 1 10 8` | HOLD | SKIP | 1 | 21 | 9 | STOP |
| e | `R A 2 4 12` | RESET | ADD | 2 | 9 | 10 | OPEN |
| f | `R A 3 4 12` | HOLD | SKIP | 1 | 21 | 9 | STOP |
| g | `R A 2 5 12` | HOLD | SKIP | 1 | 21 | 9 | STOP |

### 3.3. Обоснование / Reasoning

- a. Карточки R нет. / No R card.
- b. Число 13 не совпало с 12. / Token count 13 differs from 12.
- c. Поток B отличается от A. / Stream B differs from A.
- d. Поколение 1 не выросло. / Generation 1 did not increase.
- e. Все условия выполнены. / All conditions hold.
- f. Снимок поколения 3 отсутствует. / No verified snapshot for generation 3.
- g. Номер 5 отличается от проверенного 4. / Number 5 differs from the verified 4.

Для U нужны тот же поток и поколение. Для RESET — тот же поток, более новое поколение и полное совпадение с независимо проверенным снимком. Ссылки недостаточно. Без RESET у U другое поколение, поэтому SKIP предшествует проверке STOP.

U needs the same stream and generation. RESET requires the same stream, a newer generation and an exact match to an independently verified snapshot. A reference alone is insufficient. Without RESET the U generation differs, so SKIP comes before the STOP check.

В e ссылка на 4 верна, 9 больше 4. / In e the link to 4 matches and 9 exceeds 4. `12 − 2 = 10`.

### 3.4. Два пути / Two paths

Оба начала / Both starts — `A 1 21 9 OPEN`

| Шаг / Step | I | II |
|---|---|---|
| 1 | BREAK · `A 1 21 9 STOP` | ADD · `A 1 22 13 OPEN` |
| 2 | RESET · `A 2 4 12 OPEN` | RESET · `A 2 4 12 OPEN` |
| 3 | ADD · `A 2 12 7 OPEN` | ADD · `A 2 12 7 OPEN` |

Только путь II ссылается на 21. После RESET оба пути начинаются заново с одного снимка и дают `12 − 5 = 7`. По итогу разрыв не выявить.

Only path II names 21. After RESET both start afresh from one snapshot and give `12 − 5 = 7`. The result cannot reveal the break.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за семь пар решений. / 1 for seven decision pairs.
- 3.2 — 1 за семь конечных состояний. / 1 for seven final states.
- 3.3 — 1 за причины семи решений, проверку снимка, скачок и различие требований U и R. / 1 for seven reasons, snapshot verification, the jump and the different U and R requirements.
- 3.4 — 1 за оба пути со всеми решениями, состояниями и обоснованным выводом. / 1 for both paths with all decisions, states and a justified conclusion.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Принимайте равнозначные объяснения. / Accept equivalent explanations.
