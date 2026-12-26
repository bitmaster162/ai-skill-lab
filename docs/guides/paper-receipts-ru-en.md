# Кто подтвердил получение? / Who acknowledged receipt?

## Лист ученика / Learner worksheet

## Правила бумажной игры / Paper game rules

Все конверты и квитанции вымышлены. / All envelopes and receipts are fictional.

Новый конверт получает цель K и флаги (T,A) = (0,0). Значения 0 или 1 действуют только внутри конверта.

Each envelope starts with target K and flags (T,A) = (0,0). Values of 0 or 1 apply only within that envelope.

| Поле / Field | Значение / Meaning | K |
|---|---|---|
| desk | Стол / Desk | P |
| message | Карточка / Card | M |
| version | Редакция / Version | 2 |
| sender | Отправитель / Sender | L |
| recipient | Адресат / Recipient | R |
| attempt | Попытка / Attempt | 2 |

Проверьте шесть полей цели, роль (`role`) и имя (`who`) выдавшего квитанцию. Требуется точное совпадение всех восьми полей.

Check the six target fields and the issuer’s role (`role`) and name (`who`). All eight must match exactly.

| Бумага / Paper | Значение / Meaning | role | who | Зачёт / Credit |
|---|---|---|---|---|
| D | Доставка в ячейку / Delivery to the mailbox | courier | Kt | T |
| ACK | Подтверждение получения / Acknowledgement of receipt | recipient | R | A |
| W | Истёк срок ожидания / Waiting period expired | — | — | Нет / None |

У D и ACK все поля по умолчанию совпадают с текущей целью и таблицей. Скобки меняют только указанные поля одной бумаги. Знак `?` означает неизвестное значение. Угадывать его нельзя.

By default D and ACK match the current target and the table. Brackets override only the listed fields of one paper. A `?` means unknown. Never guess the value.

Читайте слева направо. Подходящая D даёт T = 1. Подходящая ACK даёт A = 1 даже без D. Полученные единицы сохраняются при повторе, чужой бумаге и W.

Read left to right. A valid D sets T to 1. A valid ACK sets A to 1 even without D. Repeats, unrelated papers and W cannot clear either flag.

Ноль означает нехватку доказательств. ACK не доказывает выполнения поручения. Игра не разрешает повторную отправку.

Zero means insufficient evidence. ACK does not prove task completion. The game never authorises resending.

### Упрощённое правило H / Shortcut H

H равно 1 тогда и только тогда, когда на последней открытой бумаге виден код ACK. Все поправки игнорируются. Сравнивайте H только с A.

H equals 1 exactly when the last opened paper shows ACK. All changes in brackets are ignored. Compare H only with A.

Метки конвертов A–L независимы от кодов и флагов. / Envelope labels A–L are separate from codes and flags.

## 1. Проверка двенадцати конвертов / Checking twelve envelopes

**1.1.** В каждой строке новый конверт. Заполните H, T, A и обоснуйте каждую строку.

Each row is a new envelope. Fill in H, T, A and justify each row.

**1.2.** Определите класс по паре (H,A). / Classify each row by (H,A).

| Класс / Class | (H,A) | Значение / Meaning |
|---|---|---|
| TP | (1,1) | Верное подтверждение / True positive |
| FP | (1,0) | Ложное подтверждение / False positive |
| FN | (0,1) | Пропущенное подтверждение / False negative |
| TN | (0,0) | Верное отсутствие подтверждения / True negative |

| Метка / Label | Бумаги / Papers | H | T | A | Класс / Class | Причина / Reason |
|---|---|---|---|---|---|---|
| A | `D ACK` | `_` | `_` | `_` | `__` | `________` |
| B | `ACK D` | `_` | `_` | `_` | `__` | `________` |
| C | `W D` | `_` | `_` | `_` | `__` | `________` |
| D | `D ACK[attempt=1]` | `_` | `_` | `_` | `__` | `________` |
| E | `D ACK[who=X]` | `_` | `_` | `_` | `__` | `________` |
| F | `ACK[role=sender]` | `_` | `_` | `_` | `__` | `________` |
| G | `ACK W` | `_` | `_` | `_` | `__` | `________` |
| H | `ACK[version=?]` | `_` | `_` | `_` | `__` | `________` |
| I | `ACK[desk=Q] ACK` | `_` | `_` | `_` | `__` | `________` |
| J | `D[who=X] ACK` | `_` | `_` | `_` | `__` | `________` |
| K | `W` | `_` | `_` | `_` | `__` | `________` |
| L | `D ACK[message=N]` | `_` | `_` | `_` | `__` | `________` |

**1.3.** Запишите суммы флагов, число и метки строк каждого класса. Проверьте общее число строк и восстановите суммы H и A через классы.

Record flag totals, class counts and row labels. Check the total number of rows and recover the H and A totals from the classes.

H `___` · T `___` · A `___`

| Класс / Class | Число / Count | Метки / Labels |
|---|---|---|
| TP | `___` | `____________` |
| FP | `___` | `____________` |
| FN | `___` | `____________` |
| TN | `___` | `____________` |

Проверки / Checks — `____________`

**1.4.** Объясните по одному примеру FP и FN. Почему H расходится с A?

Explain one FP and one FN. Why does H differ from A?

`____________`

`____________`

## 2. Одно изменение за раз / One change at a time

В каждой строке одна бумага и новая цель K. / Each row has one paper and a fresh copy of K.

**2.1.** Заполните H, T, A для обычной ACK и восьми подмен в строках 1–9.

Complete H, T, A for the ordinary ACK and eight substitutions in rows 1–9.

| № | Бумага / Paper | H | T | A |
|---|---|---|---|---|
| 1 | `ACK` | `_` | `_` | `_` |
| 2 | `ACK[desk=Q]` | `_` | `_` | `_` |
| 3 | `ACK[message=N]` | `_` | `_` | `_` |
| 4 | `ACK[version=3]` | `_` | `_` | `_` |
| 5 | `ACK[sender=J]` | `_` | `_` | `_` |
| 6 | `ACK[recipient=U]` | `_` | `_` | `_` |
| 7 | `ACK[attempt=3]` | `_` | `_` | `_` |
| 8 | `ACK[role=courier]` | `_` | `_` | `_` |
| 9 | `ACK[who=Kt]` | `_` | `_` | `_` |
| 10 | `ACK[attempt=?]` | `_` | `_` | `_` |
| 11 | `D[who=R]` | `_` | `_` | `_` |
| 12 | `D[role=recipient]` | `_` | `_` | `_` |

**2.2.** Для каждой строки 2–9 назовите поле, пропуск проверки которого дал бы ложное совпадение. Объясните независимость проверок роли и имени.

For each row 2–9, identify the field whose omission would cause a false match. Explain why role and name require independent checks.

`____________`

`____________`

**2.3.** Заполните строки 10–12. Объясните неизвестное значение и обе ошибки в данных курьера.

Complete rows 10–12. Explain the unknown value and both errors in the courier details.

`____________`

**2.4.** Только здесь задайте в K `version=3`, сохранив `attempt=2`. Заполните H, T, A для двух отдельных конвертов. Почему исходная K не выявляет обмен значений?

Only here, set `version=3` in K and keep `attempt=2`. Fill in H, T, A for two separate envelopes. Why does the original K hide a swap?

| Бумага / Paper | H | T | A |
|---|---|---|---|
| ACK с новой целью / ACK matching the new target | `_` | `_` | `_` |
| `ACK[version=2, attempt=3]` | `_` | `_` | `_` |

`____________`

## 3. Открываем бумаги по очереди / Opening papers in sequence

**3.1.** Один новый конверт с исходной K. Обе D — копии одной квитанции. Заполните H, T, A на каждом шаге и объясните переходы.

Use one fresh envelope with the original K. Both D papers are copies of one receipt. Fill in H, T, A at each step and explain the transitions.

| Шаг / Step | Бумага / Paper | H | T | A |
|---|---|---|---|---|
| 1 | `ACK[attempt=1]` | `_` | `_` | `_` |
| 2 | `W` | `_` | `_` | `_` |
| 3 | `D` | `_` | `_` | `_` |
| 4 | `D` | `_` | `_` | `_` |
| 5 | `ACK` | `_` | `_` | `_` |
| 6 | `W` | `_` | `_` | `_` |

`____________`

**3.2.** Переложите те же бумаги и начните заново. Найдите конечные H, T, A. Сравните с 3.1 и объясните влияние порядка.

Rearrange the same papers and start again. Find the final H, T, A. Compare with 3.1 and explain the effect of order.

`ACK W D D W ACK[attempt=1]`

H `___` · T `___` · A `___`

`____________`

**3.3.** Для каждого состояния укажите, что подтверждено и чего заключить нельзя. Отдельно рассмотрите выполнение поручения.

For each state, identify what is confirmed and what remains unknown. Address task completion separately.

| (T,A) | Вывод и ограничения / Conclusion and limits |
|---|---|
| (0,0) | `____________` |
| (1,0) | `____________` |
| (0,1) | `____________` |
| (1,1) | `____________` |

**3.4.** Открыта только W. Приведите два разных возможных исхода и объясните риск повторной отправки. Даёт ли игра разрешение на неё?

Only W has been opened. Give two different possible outcomes and explain the risk of sending again. Does the game authorise it?

`____________`

**Конец ученического листа / End of learner worksheet**
