# Сохранился ли выбор? / Did the selection stay the same?

## Ключ ведущего / Facilitator key

**Только для взрослых / Adults only**

Сначала выдайте только лист участника. Ключ общедоступен.

Share only the worksheet first. The key is public.

## 1. Каталог и язык / Catalogue and language

**1.1.** Позиции при смене языка / Positions during language changes

| ID | Позиция RU / RU position | Позиция EN / EN position | Снова RU / Back to RU |
|---|---:|---:|---:|
| K-07 | 1 | 3 | 1 |
| K-12 | 2 | 1 | 2 |
| K-30 | 3 | 2 | 3 |

**1.2.** Сохранённый выбор / Preserved selection

| Этап / Stage | ID | Подпись / Label | см / cm |
|---|---|---|---:|
| RU | K-12 | 1,2 м | 124 |
| EN | K-12 | 1.2 m | 124 |
| RU | K-12 | 1,2 м | 124 |

**1.3.** Ловушка позиции / Position trap

Если запомнить позицию 2, получится K-12 → K-30 → K-12.

Keeping position 2 produces K-12 → K-30 → K-12.

В EN выбран отрезок 250 см вместо 124 см. Возврат к RU скрывает ошибку.

EN shows 250 cm instead of 124 cm. Returning to RU hides the error.

**1.4.** Совпадающие подписи / Matching labels

У K-07 (121 см) и K-12 (124 см) в каждом языке одинаковая подпись. Выбрать по ней один отрезок нельзя. Разница длин составляет 124 − 121 = 3 см.

K-07 (121 cm) and K-12 (124 cm) share a label in each language. The label alone cannot identify one piece. Their lengths differ by 124 − 121 = 3 cm.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за девять позиций. / 1 for all nine positions.
- 1.2 — 1 за три пары ID и подписи, а также длину. / 1 for three ID–label pairs and length.
- 1.3 — 1 за три ID и объяснение ошибки. / 1 for three IDs and the explanation.
- 1.4 — 1 за ID, длины, разницу и неоднозначность. / 1 for IDs, lengths, difference and ambiguity.

## 2. Две карточки выбора / Two selection cards

**2.1.** Состояния формы / Form states

| Строка / Row | Состояние / State | Текущий ID / Current ID | Причина / Reason |
|---|---|---|---|
| a | READY | K-12 | Один известный ID на A. / One known ID on A. |
| b | READY | K-30 | Один известный ID на B. / One known ID on B. |
| c | READY | K-07 | Точный повтор. / Exact repeat. |
| d | CONFLICT | — | Два разных известных ID. / Two distinct known IDs. |
| e | UNKNOWN | — | K-99 отсутствует в каталоге. / K-99 is absent from the catalogue. |
| f | UNKNOWN | — | Указана подпись RU. / An RU label was supplied. |
| g | EMPTY | — | Обе карточки пусты. / Both cards are empty. |
| h | UNKNOWN | — | Строчная k отличается от K. / Lowercase k differs from K. |
| i | UNKNOWN | — | Пропущен ведущий ноль. / The leading zero is missing. |
| j | UNKNOWN | — | Указана подпись EN. / An EN label was supplied. |

**2.2.** Подсчёт / Counts

| Состояние / State | Число / Count |
|---|---:|
| READY | 3 |
| CONFLICT | 1 |
| UNKNOWN | 5 |
| EMPTY | 1 |

В c один ID повторён. В d их два, приоритет не задан.

Row c repeats one ID. Row d has two, with no priority rule.

**2.3.** Неизвестные записи / Unknown entries

Причины приведены в таблице 2.1. В e, h и j верный ID в одном поле не устраняет ошибку в другом. В g обе записи пусты.

See the reasons in 2.1. In e, h and j a valid ID cannot fix the other entry. Both entries in g are empty.

**2.4.** Последовательность одной формы / One form over time

| Шаг / Step | Язык / Language | A | B | Состояние / State | ID | Продолжить / Proceed |
|---|---|---|---|---|---|---|
| 1 | RU | K-12 | — | READY | K-12 | Да / Yes |
| 2 | RU | K-07 | K-12 | CONFLICT | — | Нет / No |
| 3 | EN | K-07 | K-12 | CONFLICT | — | Нет / No |
| 4 | EN | K-12 | K-99 | UNKNOWN | — | Нет / No |
| 5 | EN | K-12 | K-12 | READY | K-12 | Да / Yes |

Прежний выбор теряет силу на шаге 2. Смена языка сохраняет конфликт. На шаге 4 мешает K-99. Только явное согласование на шаге 5 снимает блокировку.

The old choice expires at step 2. Switching languages preserves the conflict. K-99 blocks step 4. Explicit agreement at step 5 restores the choice.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за десять состояний и ID или тире. / 1 for ten states and IDs or dashes.
- 2.2 — 1 за суммы и сравнение c и d. / 1 for counts and the c–d comparison.
- 2.3 — 1 за пять причин, правило UNKNOWN и отличие g. / 1 for five reasons, the UNKNOWN rule and how g differs.
- 2.4 — 1 за пять шагов с обоснованием. / 1 for five steps with reasons.

## 3. Решение сервера / Server decision

**3.1.** Статусы ответов / Reply statuses

| Строка / Row | Статус / Status | Причина / Reason |
|---|---|---|
| p | ACCEPTED | T1 и K-12 совпали, YES. / T1 and K-12 match, YES. |
| q | REJECTED | T2 и K-12 совпали, NO. / T2 and K-12 match, NO. |
| r | UNCONFIRMED | Ответ отсутствует. / No reply. |
| s | UNCONFIRMED | Ответ относится к T3 вместо T4. / Reply belongs to T3 instead of T4. |
| t | UNCONFIRMED | Указан K-07 вместо K-12. / Reply gives K-07 instead of K-12. |
| u | UNCONFIRMED | OK подтверждает получение сообщения. / OK confirms receipt. |

**3.2.** Итоги / Totals

- ACCEPTED — 1
- REJECTED — 1
- UNCONFIRMED — 4

Доля подтверждённого принятия / Confirmed acceptance fraction — **1/6**.

Включаем и r без ответа.

Include r despite the missing reply.

**3.3.** Две независимые проверки / Two independent checks

В s различаются попытки T4 и T3. В t под одной подписью скрыты разные ID, K-12 и K-07.

In s, attempts T4 and T3 differ. In t, the same short label hides distinct IDs, K-12 and K-07.

**3.4.** Границы подтверждения / Limits of confirmation

READY подтверждает проверку формы, OK — получение сообщения. При совпадении попытки и ID ответ сервера YES означает принятие, NO — отказ.

READY confirms form validation and OK confirms receipt. Only when the attempt and ID match does the server’s YES establish acceptance or its NO establish rejection.

При UNCONFIRMED исход неизвестен. Явный отказ есть только в q.

UNCONFIRMED leaves the outcome unknown. Only q proves rejection.

**Дополнительная проверка без баллов / Ungraded check**

| Строка / Row | Статус / Status | Причина / Reason |
|---|---|---|
| s− | UNCONFIRMED | В ответе попытка T3 вместо T4. / The reply names attempt T3 instead of T4. |
| t− | UNCONFIRMED | В ответе ID K-07 вместо K-12. / The reply names K-07 instead of K-12. |

Ошибки правила «Любой NO означает REJECTED» — 0/6 в исходной группе и 2/2 в дополнительной. В обоих новых случаях отказ по текущему выбору не подтверждён. Исходная доля принятий 1/6 и максимум 12 баллов сохраняются.

The rule “Any NO means REJECTED” fails on 0/6 original cases and 2/2 extra cases. Neither new reply establishes rejection of the current choice. The original acceptance fraction stays at 1/6 and the maximum score stays at 12 points.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за шесть статусов с причинами. / 1 for six statuses with reasons.
- 3.2 — 1 за три числа и долю 1/6. / 1 for three counts and the fraction 1/6.
- 3.3 — 1 за оба расхождения и роль подписи. / 1 for both mismatches and the role of the label.
- 3.4 — 1 за смысл READY, OK и трёх исходов. / 1 for explaining READY, OK and all three outcomes.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Принимайте равнозначные объяснения.

Accept equivalent explanations.
