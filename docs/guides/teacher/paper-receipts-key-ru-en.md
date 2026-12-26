# Кто подтвердил получение? / Who acknowledged receipt?

## Только преподавателю / Instructor only

Выдавайте только лист ученика. Ключ открыт, предварительный просмотр исключает независимую оценку.

Distribute only the worksheet. The key is public. Seeing answers in advance prevents independent assessment.

## 1. Проверка конвертов / Checking envelopes

### 1.1–1.2. Флаги и классы / Flags and classes

H смотрит на последний код. T и A сохраняют доказательства. / H uses the last code. T and A retain evidence.

| Метка / Label | Бумаги / Papers | H | T | A | Класс / Class | Причина / Reason |
|---|---|---:|---:|---:|---|---|
| A | `D ACK` | 1 | 1 | 1 | TP | Обе подходят. / Both match. |
| B | `ACK D` | 0 | 1 | 1 | FN | D последняя, ACK сохраняется. / D is last, ACK persists. |
| C | `W D` | 0 | 1 | 0 | TN | Подходит только D. / Only D qualifies. |
| D | `D ACK[attempt=1]` | 1 | 1 | 0 | FP | Другая попытка. / Different attempt. |
| E | `D ACK[who=X]` | 1 | 1 | 0 | FP | X вместо R. / X instead of R. |
| F | `ACK[role=sender]` | 1 | 0 | 0 | FP | Неверная роль. / Wrong role. |
| G | `ACK W` | 0 | 0 | 1 | FN | W сохраняет A. / W leaves A set. |
| H | `ACK[version=?]` | 1 | 0 | 0 | FP | Редакция неизвестна. / Version unknown. |
| I | `ACK[desk=Q] ACK` | 1 | 0 | 1 | TP | Вторая ACK подходит. / Second ACK matches. |
| J | `D[who=X] ACK` | 1 | 0 | 1 | TP | D выдана не Kt, ACK подходит. / D issuer is not Kt, ACK matches. |
| K | `W` | 0 | 0 | 0 | TN | Свидетельств нет. / No evidence. |
| L | `D ACK[message=N]` | 1 | 1 | 0 | FP | Другая карточка. / Different card. |

### 1.3. Итоги / Totals

**H = 8 · T = 6 · A = 5**

| Класс / Class | Число / Count | Метки / Labels |
|---|---:|---|
| TP | 3 | A, I, J |
| FP | 5 | D, E, F, H, L |
| FN | 2 | B, G |
| TN | 2 | C, K |

- Все строки / All rows — `3 + 5 + 2 + 2 = 12`
- H — `TP + FP = 3 + 5 = 8`
- A — `TP + FN = 3 + 2 = 5`
- T — A, B, C, D, E, L

### 1.4. Противоположные ошибки / Opposite errors

В строке D последняя ACK относится к другой попытке. H ошибочно засчитывает её. В строке B поздняя D скрывает от H правильную ACK.

In row D, H counts the last ACK despite the wrong attempt. In row B, a later D hides a valid ACK from H.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за все флаги и причины. / 1 for all flags and reasons.
- 1.2 — 1 за 12 классов. / 1 for all 12 classifications.
- 1.3 — 1 за суммы, метки, числа классов и проверки. / 1 for totals, labels, class counts and checks.
- 1.4 — 1 за объяснение одного FP и одного FN. / 1 for explaining one FP and one FN.

## 2. Одно изменение за раз / One change at a time

### 2.1–2.3. Независимые проверки / Independent checks

| № | Бумага / Paper | H | T | A | Проверяемое поле / Field tested |
|---|---|---:|---:|---:|---|
| 1 | `ACK` | 1 | 0 | 1 | Все совпали / All match |
| 2 | `ACK[desk=Q]` | 1 | 0 | 0 | desk |
| 3 | `ACK[message=N]` | 1 | 0 | 0 | message |
| 4 | `ACK[version=3]` | 1 | 0 | 0 | version |
| 5 | `ACK[sender=J]` | 1 | 0 | 0 | sender |
| 6 | `ACK[recipient=U]` | 1 | 0 | 0 | recipient |
| 7 | `ACK[attempt=3]` | 1 | 0 | 0 | attempt |
| 8 | `ACK[role=courier]` | 1 | 0 | 0 | role |
| 9 | `ACK[who=Kt]` | 1 | 0 | 0 | who |
| 10 | `ACK[attempt=?]` | 1 | 0 | 0 | attempt |
| 11 | `D[who=R]` | 0 | 0 | 0 | who |
| 12 | `D[role=recipient]` | 0 | 0 | 0 | role |

В строках 2–9 пропуск проверки указанного поля дал бы ложный зачёт A. В строке 8 верно только имя выдавшего, в 9 — только его роль.

In rows 2–9, skipping the listed check would falsely award A. Of the issuer details, only the name is correct in row 8 and only the role in row 9.

В 10 неизвестная попытка не подтверждает совпадения с 2. В 11 указан R вместо Kt, в 12 — recipient вместо courier. Обе D не дают T. Только подходящая ACK даёт A.

In 10 the unknown attempt does not establish a match with 2. Row 11 gives R instead of Kt, row 12 recipient instead of courier. Neither D earns T. Only a valid ACK earns A.

### 2.4. Перестановка значений / Swapping values

Новая цель / New target — `version=3, attempt=2`

| Бумага / Paper | H | T | A |
|---|---:|---:|---:|
| ACK с новой целью / ACK matching the new target | 1 | 0 | 1 |
| `ACK[version=2, attempt=3]` | 1 | 0 | 0 |

Обмен двух двоек незаметен. Обмен 3 и 2 нарушает оба совпадения.

Swapping two 2s changes nothing. Swapping 3 and 2 breaks both matches.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за флаги строк 1–9. / 1 for flags in rows 1–9.
- 2.2 — 1 за восемь полей и независимость роли и имени. / 1 for eight fields and the independence of role and name.
- 2.3 — 1 за строки 10–12 и три объяснения. / 1 for rows 10–12 and three explanations.
- 2.4 — 1 за оба результата и объяснение перестановки. / 1 for both results and explaining the swap.

## 3. Порядок открытия / Opening order

### 3.1. Шесть шагов / Six steps

| Шаг / Step | Бумага / Paper | H | T | A | Переход / Transition |
|---|---|---:|---:|---:|---|
| 1 | `ACK[attempt=1]` | 1 | 0 | 0 | Чужая попытка. / Different attempt. |
| 2 | `W` | 0 | 0 | 0 | Нет свидетельства. / No evidence. |
| 3 | `D` | 0 | 1 | 0 | Подтверждена доставка. / Delivery confirmed. |
| 4 | `D` | 0 | 1 | 0 | Точный повтор. / Exact repeat. |
| 5 | `ACK` | 1 | 1 | 1 | Подтверждено получение. / Receipt acknowledged. |
| 6 | `W` | 0 | 1 | 1 | Оба свидетельства сохранены. / Both persist. |

### 3.2. Перестановка / Rearrangement

`ACK W D D W ACK[attempt=1]`

Конечные значения / Final values — **H = 1, T = 1, A = 1**.

В 3.1 последняя W даёт H = 0. В 3.2 последняя ACK даёт H = 1 вопреки неверной попытке. Достаточно одной подходящей D и одной подходящей ACK, поэтому порядок и повторы не меняют итоговые T и A.

In 3.1 the last W gives H = 0. In 3.2 the final ACK gives H = 1 despite a wrong attempt. One valid D and one valid ACK suffice, so order and repeats leave final T and A unchanged.

### 3.3. Границы выводов / Limits of inference

| (T,A) | Подтверждено и неизвестно / Confirmed and unknown |
|---|---|
| (0,0) | Нет подходящих свидетельств. Фактический исход неизвестен. / No qualifying evidence. The actual outcome is unknown. |
| (1,0) | Есть доставка в ячейку. Подтверждения от R нет. / Mailbox delivery is established. No acknowledgement from R. |
| (0,1) | Есть подтверждение R. Свидетельства доставки от Kt нет. / R acknowledged receipt. Delivery evidence from Kt is absent. |
| (1,1) | Подтверждены доставка и получение. / Both delivery and acknowledgement are established. |

Ни одно состояние не доказывает выполнения поручения.

No state establishes task completion.

### 3.4. Неопределённость после W / Uncertainty after W

- Конверт ещё не доставлен. / The envelope has not yet been delivered.
- Конверт уже получен, но квитанции пока отсутствуют. / The recipient has received the envelope, but both receipts are missing.

Одна W совместима с обоими исходами. Повторная отправка может создать дубликат. Игра не разрешает повторную отправку ни при каком состоянии.

W alone is compatible with both outcomes. Sending again could create a duplicate. The game never authorises sending again in any state.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за шесть строк и переходы. / 1 for six rows and transitions.
- 3.2 — 1 за конечные флаги и объяснение влияния порядка. / 1 for final flags and explaining the effect of order.
- 3.3 — 1 за четыре состояния и ограничение вывода о выполнении. / 1 for four states and the limit on inferring completion.
- 3.4 — 1 за два исхода, риск дубликата и отсутствие разрешения. / 1 for two outcomes, duplicate risk and absence of authorisation.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Каждый полностью выполненный подпункт приносит один балл. Принимаются равнозначные объяснения.

Each fully completed subtask earns one point. Accept equivalent explanations.
