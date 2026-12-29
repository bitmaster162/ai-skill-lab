# AI Skill Lab · Можно ли доверять сводке ИИ? / Can we trust the AI summary?

**Лист участника · Participant worksheet**  
[Русский](#ru) · [English](#en)

## RU

Вы проверяете черновик сводки для руководителя книжного каталога. Помощник предлагает раздел для каждой книги. Редактор сверяет его ответы с заранее утверждёнными метками. Ваша работа — показать расчёт и заменить спорную фразу короткой запиской, по которой другой человек сможет повторить проверку.

Все числа, события и фразы вымышлены. Нужны бумага и карандаш. Допускается обычный калькулятор. Ничего не отправляйте и не вводите данные своей организации.

- **45 минут.** Выполните А и защитите вывод на новой карточке.
- **90 минут.** Выполните А и Б, затем защитите оба вывода на новой карточке.
- Сначала запишите собственный ответ. Сохраните первую версию, исправления пометьте отдельно. Если уже видели решение, сообщите ведущему до начала.

### Разминка

По указанию ведущего откройте [сравнение моделей](../guides/comparing-model-scores-ru-en.md) и проверьте IC в паре 1B. Затем в [подписях к таблицам](../guides/checking-table-claims-ru-en.md) выполните часть 1. В какой колонке действительно изменилось число?

### А · Проверка заявления о точности

Две редакции отчёта об одних и тех же 50 карточках. В каждой строке указано, сколько разделов выбрано верно. У каждой карточки одна утверждённая метка. Пустых ответов нет.

| Отчёт | Карточек | Обычное правило | Помощник |
|---|---:|---:|---:|
| v1 | 50 | 43 | 42 |
| v2 | 50 | 40 | 42 |

> Черновик. В v2 помощник стал точнее на 6 процентных пунктов благодаря новой настройке. Оба условия выполнены.

Для рекомендации по этой таблице требуются одновременно точность помощника в v2 **не ниже 84%** и преимущество над обычным правилом в v2 **не меньше 4 процентных пунктов**. Равенство допустимо. Эти пороги заданы только для упражнения.

1. Разделите каждое число верных ответов на число карточек в строке. Переведите доли в проценты. Преимущество равно точности помощника минус точность обычного правила в той же строке.
2. Сравните v2 с v1 отдельно для помощника, обычного правила и преимущества. Сохраните знаки и единицы. С чем в таблице можно связать число 6?
3. Проверьте каждое условие отдельно. Какая часть черновика требует сведений, которых здесь нет? Напишите замену в двух предложениях.
4. Отдельная проверка. В v2 один ответ помощника переклассифицировали из верного в ошибочный. Всего по-прежнему 50 карточек. Пересчитайте оба условия и решение, сохранив первый ответ.

| Ваш расчёт | Обычное правило | Помощник | Преимущество |
|---|---|---|---|
| v1 | `____ / 50 = ____ %` | `____ / 50 = ____ %` | ____ п.п. |
| v2 | `____ / 50 = ____ %` | `____ / 50 = ____ %` | ____ п.п. |
| Изменение v2 − v1 | ____ п.п. | ____ п.п. | ____ п.п. |
| v2 после правки | `____ / 50 = ____ %` | `____ / 50 = ____ %` | ____ п.п. |

**Условия до правки** ____ / ____ · **после** ____ / ____  
**Моя записка** __________________________________________________________  
**Что ещё нужно проверить** ______________________________________________

### Б · Проверка заявления о завершении

Только для маршрута на 90 минут. Перед началом разберите [четыре коротких журнала, п. 2.4](../guides/ordered-events-ru-en.md) и [квитанции, строки D и G, п. 3.4](../guides/paper-receipts-ru-en.md). Ниже действует отдельное правило учебной редакции.

> Черновик. В каждой из четырёх строк есть N. Все четыре проверки завершены, а получатель одобрил отчёт.

Для итоговой доли берите только попытки v2, в которых начало S произошло строго раньше завершения разметки C. В числитель попадают те из них, где после C зафиксирована проверка N. Все три события должны относиться к одной попытке и редакции. Число после @ задаёт время, порядок доставки не важен. Одинаковые копии события с одним ID учитывайте один раз. В каждой строке все события относятся к v2, кроме явных пометок в скобках.

| Попытка | Записи в порядке доставки | Засчитать C? | Засчитать N? Почему? |
|---|---|---|---|
| L1 | `a:S@1 b:C@4 c:N@6 c:N@6` | ____ | ____ |
| L2 | `d:S@1 e:C@4 f:N@4` | ____ | ____ |
| L3 | `g:S@1 h:C@5 i:N@8(v1)` | ____ | ____ |
| L4 | `j:N@8 k:S@1 l:C@5` | ____ | ____ |

Отдельная квитанция адресата гласит «Отчёт v2 получен». В ней нет решения по содержанию.

- Доставок ____ · Уникальных событий во всех версиях ____ · Попытки в знаменателе ____ · Попытки в числителе ____ · Доля ____ / ____.
- Какие записи подтверждают ваш расчёт? Для каждой исключённой проверки назовите причину. Что квитанция позволяет сказать о v2? Какого документа не хватает для вывода об одобрении?
- **Исправленная записка** ___________________________________________________

### Самостоятельная демонстрация

Получите у ведущего новые данные. До подсказок и разбора покажите расчёт на чистом листе. При смене одного условия оставьте первый вывод видимым. Для 90 минут приложите журнал с пометками и отдельно объясните квитанцию.

Перенесите числа с новой карточки. Примените те же два порога. Проверяйте только те утверждения, которые дал ведущий. Для второй части длинного маршрута пользуйтесь выданной копией журнала и квитанцией этого варианта.

| Новая карточка ____ | Обычное правило, верно из 50 | Помощник, верно из 50 | Преимущество в п.п. |
|---|---:|---:|---:|
| v1 | ____ | ____ | ____ |
| v2 | ____ | ____ | ____ |
| v2 после изменения | ____ | ____ | ____ |

| Передайте проверяющему | Заполните без имён и контактов |
|---|---|
| Карточка и редакции | ____ |
| Проверяемая фраза и строки-основания | ____ |
| Доли, разности и решение по каждому порогу | ____ |
| Исправленная записка и предел вывода | ____ |
| Изменено одно условие. Что осталось верным? | ____ |
| Только 90 минут. Цепочки, доля, квитанция, недостающее свидетельство | ____ |

---

## EN

You are checking a draft for the manager of a book catalogue. An assistant suggests a section for each book. An editor checks its choices against labels agreed in advance. Show your work and replace the disputed claim with a short note another person can verify.

All figures, events and statements are fictional. Use paper and a pencil. A basic calculator is fine. Send nothing and use no information from your organisation.

- **45 minutes.** Complete A and defend your conclusion using a fresh card.
- **90 minutes.** Complete A and B, then defend both conclusions using a fresh card.
- Record your own answer first. Keep the original and mark corrections separately. Tell the facilitator before starting if you have already seen the solution.

### Warm-up

When prompted, open [Comparing model scores](../guides/comparing-model-scores-ru-en.md) and check IC for the 1B pair. Then complete Part 1 of [Can you trust a table caption?](../guides/checking-table-claims-ru-en.md). Which column actually changed?

### A · Check an accuracy claim

Two editions of a report cover the same 50 cards. Each row gives the number of correct section assignments. Every card has one agreed label. All cards received answers.

| Report | Cards | Standard rule | Assistant |
|---|---:|---:|---:|
| v1 | 50 | 43 | 42 |
| v2 | 50 | 40 | 42 |

> Draft. A new setting made the assistant 6 percentage points more accurate in v2. Both conditions are met.

A recommendation on this table requires both **at least 84%** assistant accuracy in v2 and **at least 4 percentage points** above the standard rule in v2. Equality qualifies. These thresholds apply only to this exercise.

1. Divide each correct count by the number of cards in its row. Convert the fractions to percentages. The margin is assistant accuracy minus standard-rule accuracy in the same row.
2. Calculate v2 minus v1 separately for the assistant, the standard rule and the margin. Keep signs and units. What could the 6 in the draft refer to?
3. Check each condition separately. Which part of the draft needs information you do not have? Write a two-sentence replacement.
4. Separate check. In v2 one correct assistant answer is reclassified as incorrect. The total remains 50. Recheck both conditions and the decision. Keep the first answer.

| Your calculation | Standard rule | Assistant | Margin |
|---|---|---|---|
| v1 | `____ / 50 = ____ %` | `____ / 50 = ____ %` | ____ pp |
| v2 | `____ / 50 = ____ %` | `____ / 50 = ____ %` | ____ pp |
| Change v2 − v1 | ____ pp | ____ pp | ____ pp |
| v2 after correction | `____ / 50 = ____ %` | `____ / 50 = ____ %` | ____ pp |

**Conditions before correction** ____ / ____ · **after** ____ / ____  
**My note** ______________________________________________________________  
**What still needs checking** _______________________________________________

### B · Check a completion claim

For the 90-minute route only. First discuss [the four short logs in 2.4](../guides/ordered-events-ru-en.md) and [the receipts in rows D and G and question 3.4](../guides/paper-receipts-ru-en.md). This exercise uses its own editorial rule.

> Draft. Every row has an N. All four reviews are complete and the recipient approved the report.

The denominator includes only v2 attempts in which work started (S) strictly before labelling finished (C). Count an attempt in the numerator if a review (N) was recorded strictly after C. All three events must belong to the same attempt and edition. The number after @ gives the event time. Delivery order does not matter. Count identical copies with the same event ID once. All events in each row refer to v2 unless explicitly marked otherwise in parentheses.

| Attempt | Entries in delivery order | Credit C? | Credit N? Why? |
|---|---|---|---|
| L1 | `a:S@1 b:C@4 c:N@6 c:N@6` | ____ | ____ |
| L2 | `d:S@1 e:C@4 f:N@4` | ____ | ____ |
| L3 | `g:S@1 h:C@5 i:N@8(v1)` | ____ | ____ |
| L4 | `j:N@8 k:S@1 l:C@5` | ____ | ____ |

A separate acknowledgement from the recipient says “Report v2 received.” It gives no decision on the content.

- Deliveries ____ · Unique events across all editions ____ · Attempts in denominator ____ · Attempts in numerator ____ · Fraction ____ / ____.
- Which entries support your calculation? Explain each excluded review. What does the acknowledgement establish for v2? What record would establish approval?
- **Corrected note** ________________________________________________________

### Independent demonstration

Get fresh data from the facilitator. Show your work on a blank sheet before hints or discussion. Keep the initial conclusion visible when one condition changes. For 90 minutes, include the annotated log and explain the acknowledgement separately.

Copy the counts from the fresh card. Use the same two thresholds. Evaluate only the claims supplied by the facilitator. For the second part of the longer route, use the log and acknowledgement supplied for this variant.

| Fresh card ____ | Standard rule, correct out of 50 | Assistant, correct out of 50 | Margin in pp |
|---|---:|---:|---:|
| v1 | ____ | ____ | ____ |
| v2 | ____ | ____ | ____ |
| v2 after change | ____ | ____ | ____ |

| Hand over to the reviewer | Complete without names or contact details |
|---|---|
| Card and editions | ____ |
| Claim and supporting rows | ____ |
| Fractions, differences and decision for each threshold | ____ |
| Corrected note and limit of the conclusion | ____ |
| One condition changed. What remains true? | ____ |
| 90 minutes only. Chains, fraction, acknowledgement, missing evidence | ____ |
