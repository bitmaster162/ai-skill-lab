# Сохранился ли выбор? / Did the selection stay the same?

## Лист участника / Participant worksheet

**Только для взрослых / Adults only**

На бумаге проверьте выбор ленты в вымышленной форме. «—» означает отсутствие значения. Откройте отдельный общедоступный ключ после решения.

Check a ribbon selection in a fictional form on paper. A dash (—) means no value. Read the separate public key after solving the tasks.

## 1. Каталог и язык / Catalogue and language

| ID | см / cm | Подпись RU / RU label | Подпись EN / EN label |
|---|---:|---|---|
| K-07 | 121 | 1,2 м | 1.2 m |
| K-12 | 124 | 1,2 м | 1.2 m |
| K-30 | 250 | 2,5 м | 2.5 m |

В списке видны ID и округлённая длина. При смене языка сохраняйте точный ID. Позиции начинаются с 1.

The list shows the ID and rounded length. Keep the exact ID when switching languages. Positions start at 1.

| Позиция / Position | RU | EN |
|---:|---|---|
| 1 | K-07 | K-12 |
| 2 | K-12 | K-30 |
| 3 | K-30 | K-07 |

**1.1.** Для каждого ID запишите позиции на всех этапах RU → EN → RU.

For each ID, give its position at every stage of RU → EN → RU.

`___________________`

**1.2.** Для K-12 укажите видимые ID и подпись на каждом этапе, а также длину в см.

For K-12, give the ID and label at each stage and the exact length in cm.

`___________________`

**1.3.** Сохраните только номер позиции K-12. Какие ID появятся при RU → EN → RU? Почему проверки начала и конца мало?

Keep only the position of K-12. Which IDs appear along RU → EN → RU? Why is checking the start and end insufficient?

`___________________`

**1.4.** Однозначна ли подпись «1,2 м» или «1.2 m»? Укажите ID, длины и разницу в см.

Does “1,2 м” or “1.2 m” identify one option? Give the IDs, lengths and difference in cm.

`___________________`

## 2. Две карточки выбора / Two selection cards

На карточках A и B записаны два равноправных поля для одного выбора. Сверяйте ID буквально, включая регистр, дефис и ведущие нули. Примените первое подходящее правило.

Cards A and B represent two equally ranked fields for one choice. Match IDs exactly, including case, hyphens and leading zeros. Use the first matching rule.

| Состояние / State | Условие / Condition |
|---|---|
| EMPTY | Обе карточки пусты. / Both cards are empty. |
| UNKNOWN | Есть непустое значение вне списка ID. / A nonempty entry is outside the ID list. |
| CONFLICT | Указаны два разных известных ID. / Two different known IDs are present. |
| READY | Один известный ID без ошибок, повторы допустимы. / One distinct known ID with no errors. Repeats are allowed. |

Только READY даёт текущий ID. Иначе поставьте «—» и заблокируйте продолжение. Смена языка сохраняет A и B.

Only READY gives a current ID. Otherwise mark “—” and do not proceed. Changing language preserves A and B.

Запрещены подстановки по подписи, позиции, первому варианту или прошлому выбору.

Never default to a label, position, first option or previous choice.

| Строка / Row | A | B |
|---|---|---|
| a | K-12 | — |
| b | — | K-30 |
| c | K-07 | K-07 |
| d | K-07 | K-12 |
| e | K-12 | K-99 |
| f | 1,2 м | — |
| g | — | — |
| h | k-07 | K-07 |
| i | K-7 | — |
| j | 1.2 m | K-12 |

**2.1.** Для каждой строки a–j независимо запишите состояние формы и текущий ID.

For each row a–j independently, record the form state and current ID.

`___________________`

**2.2.** Подсчитайте строки по состояниям. Чем различаются c и d?

Count each state. Why do c and d differ?

`___________________`

**2.3.** Объясните e, f, h, i и j. Может ли корректный соседний ID устранить ошибку? Чем отличается g?

Explain e, f, h, i and j. Can a valid ID in the other field resolve the error? How does g differ?

`___________________`

**2.4.** Укажите состояние, текущий ID и возможность продолжить на каждом шаге. Объясните блокировку и её снятие.

Give the state, current ID and permission to proceed at each step. Explain what blocks or restores progress.

| Шаг / Step | Действие / Action |
|---|---|
| 1 | Начните со строки a на RU. / Start with row a in RU. |
| 2 | Замените записи на строку d. / Replace the entries with row d. |
| 3 | Перейдите на EN без правок d. / Switch to EN without editing d. |
| 4 | Замените записи на строку e. / Replace the entries with row e. |
| 5 | Явно впишите K-12 в оба поля. / Explicitly write K-12 in both fields. |

`___________________`

## 3. Решение сервера / Server decision

В каждом независимом примере форма уже прошла проверку интерфейса (READY). Оцените отдельно бумажную имитацию ответа сервера.

In each independent example the form has passed the user interface check (READY). Assess the simulated server reply separately on paper.

| Статус ответа / Reply status | Условие / Condition |
|---|---|
| ACCEPTED | Совпали попытка и точный ID, получено YES. / Both attempt and exact ID match, with YES. |
| REJECTED | Совпали попытка и точный ID, получено NO. / Both attempt and exact ID match, with NO. |
| UNCONFIRMED | Все остальные случаи. / All other cases. |

OK означает только получение сообщения. Ничего не отправляйте.

OK confirms receipt only. Do not send anything.

| Строка / Row | Текущая попытка / Current attempt | Текущий ID / Current ID | Попытка ответа / Reply attempt | ID ответа / Reply ID | Ответ / Reply |
|---|---|---|---|---|---|
| p | T1 | K-12 | T1 | K-12 | YES |
| q | T2 | K-12 | T2 | K-12 | NO |
| r | T3 | K-12 | — | — | — |
| s | T4 | K-12 | T3 | K-12 | YES |
| t | T5 | K-12 | T5 | K-07 | YES |
| u | T6 | K-30 | T6 | K-30 | OK |

**3.1.** Запишите статус ответа для каждой строки p–u и краткую причину.

Record the reply status for each row p–u and give a brief reason.

`___________________`

**3.2.** Подсчитайте статусы и запишите долю подтверждённых принятий среди шести примеров.

Count each status and give the fraction of confirmed acceptances across all six examples.

`___________________`

**3.3.** Где расхождение в s и t? Может ли совпадение подписей заменить сверку ID?

What differs in s and t? Can matching labels replace an ID check?

`___________________`

**3.4.** Что доказывают READY и OK? Когда сервер принял выбор или отказал? Чем UNCONFIRMED отличается от REJECTED?

What do READY and OK prove? What establishes acceptance or rejection? How does UNCONFIRMED differ from REJECTED?

`___________________`

**Дополнительная проверка без баллов / Ungraded check**

Для каждой строки определите статус и объясните его. Сравните с правилом «Любой NO означает REJECTED». Считайте эти два случая отдельно от шести строк p–u.

Give each row a status and explain why. Compare your answers with the rule “Any NO means REJECTED”. Keep these two cases separate from the six rows p–u.

| Строка / Row | Текущая попытка / Current attempt | Текущий ID / Current ID | Попытка ответа / Reply attempt | ID ответа / Reply ID | Ответ / Reply |
|---|---|---|---|---|---|
| s− | T4 | K-12 | T3 | K-12 | NO |
| t− | T5 | K-12 | T5 | K-07 | NO |
