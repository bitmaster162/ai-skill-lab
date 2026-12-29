# Мастерская «Луна». Сколько наборов осталось? / Luna workshop. How many kits are left?

**7 минут · 7 minutes** · Все данные вымышлены. All data is fictional.

В начале занятия в мастерской было **24 набора**. ИИ сложил все числа из столбца «Выдано» и сообщил, что наборов не осталось. Проверьте ответ до того, как преподаватель назовёт число группе.

The workshop started with **24 kits**. An AI assistant added every entry in the Issued column and reported that no kits were left. Check the claim before the instructor gives the group a number.

## Журнал выдачи / Issue log

| Строка / Row | ID | Источник / Source | Запрошено / Requested | Выдано / Issued |
|---:|---|---|---:|---:|
| 1 | A01 | A | 8 | 5 |
| 2 | A02 | A | 6 | 6 |
| 3 | A02 | A | 6 | 6 |
| 4 | A03 | — | 4 | 4 |
| 5 | A04 | A | 3 | 3 |

«A» обозначает проверенную стойку выдачи. Прочерк означает, что источник неизвестен. Номер строки показывает порядок поступления и не входит в данные события.

A identifies the verified issue desk. A dash means the source is unknown. Row numbers show arrival order and are excluded when comparing events.

## Правила / Rules

### Русский

1. Начните с 24. Вычитайте фактически выданное количество один раз для каждого нового ID с источником A. Если выдали часть запроса, не списывайте разницу.
2. Если ID, источник и оба количества совпадают, пропустите точный повтор. Если у того же ID изменилось хотя бы одно поле, остановитесь и запросите сверку двух версий.
3. При пропуске источника остановитесь перед этой строкой. В обоих случаях остановки сохраните остаток после последней принятой записи, пометьте итог как «неизвестно» и отложите следующие строки. После исправления пересчитайте с начала.

### English

1. Start at 24. For each new ID from desk A, subtract the quantity actually issued once. Leave any unissued part of a request in stock.
2. Skip a repeat only when the ID, source and both quantities match. If an existing ID has any changed field, stop and ask the desk to reconcile the two versions.
3. Stop before a row with a missing source. For either stop, keep the balance after the last accepted entry, mark ending stock as unknown and set later rows aside. After a correction, replay from the start.

## Сначала решите сами / Make your prediction first

Для каждой проверки начните заново. В тестах 1 и 2 итог относится только к выбранным строкам. Запишите принятые строки, первый повтор или конфликт, место остановки, последний подтверждённый остаток и итог. Какое уточнение нужно запросить?

Start each case from scratch. In cases 1 and 2, ending stock refers only to the selected rows. Record the accepted rows, first repeat or conflict, stopping point, last confirmed balance and ending stock. What evidence would you request?

| Тест / Case | Используйте только указанные изменения / Apply only the stated changes |
|---|---|
| 1 | Только строка 1. / Row 1 only. |
| 2 | Строки 1–3 без изменений. / Rows 1–3 as printed. |
| 3 | Весь исходный журнал. / The full original log. |
| 4 | Стойка подтвердила источник A в строке 4. / The desk confirmed source A for row 4. |
| 5 | Как в тесте 4, но в строке 3 выдано 4 вместо 6. / As in case 4, but row 3 issued 4 instead of 6. |
| 6 | Как в тесте 4, но в строке 3 подтверждён отдельный ID A05. / As in case 4, but row 3 has a confirmed, distinct ID A05. |

**Проверьте ИИ.** Передайте ему правила и таблицу. Попросите показать баланс после каждой принятой строки и назвать первую строку, для которой нужны дополнительные сведения. Сравните с собственным решением. Объясните, почему ответ «0» требует двух подтверждений.

**Check the AI.** Give it the rules and the table. Ask for the balance after each accepted row and the first row that needs more evidence. Compare its reasoning with yours. Explain why a claim of zero requires two confirmations.

<details>
<summary>Ответы и разбор / Answer key and reasoning</summary>

| Тест / Case | Принятые строки / Accepted rows | Проверка / Check | Последний остаток / Last balance | Итог / Ending stock |
|---|---|---|---:|---|
| 1 | 1 | 24 − 5 | 19 | 19 |
| 2 | 1, 2 | 24 − 5 − 6 | 13 | 13 |
| 3 | 1, 2 | Повтор 3, остановка 4 / Skip 3, stop at 4 | 13 | Неизвестно / Unknown |
| 4 | 1, 2, 4, 5 | 13 − 4 − 3 | 6 | 6 |
| 5 | 1, 2 | Конфликт A02 в строке 3 / A02 conflict at row 3 | 13 | Неизвестно / Unknown |
| 6 | 1, 2, 3, 4, 5 | 24 − 5 − 6 − 6 − 4 − 3 | 0 | 0 |

Из восьми запрошенных наборов выдали пять. Три остались на полке. В исходном журнале строка 3 повторяет строку 2, а у строки 4 нет источника. Число 13 описывает последний проверенный момент. Строка 5 ждёт проверки строки 4. После подтверждения источника для A03 принимаем строки 4 и 5 и получаем 6. При конфликте A02 попросите стойку подтвердить, сколько выдали по этому ID. Не выбирайте последнюю версию автоматически.

Of eight kits requested, five were issued. Three stayed on the shelf. In the original log, row 3 repeats row 2 and row 4 lacks a source. The last verified balance is 13. Row 5 must wait for row 4. Once the source for A03 is confirmed, rows 4 and 5 bring the balance to 6. If A02 conflicts, ask the desk how many kits were issued under that ID. Do not automatically choose the latest version.

Нулевой остаток обоснован только в тесте 6. Стойка подтвердила и отдельную выдачу A05, и источник для A03. Придумывать новый ID для повтора нельзя.

Only case 6 supports zero. The desk confirmed both a separate issue under A05 and the source for A03. Never invent a new ID to make a repeat count.

**Самопроверка / Self-check** · По одному баллу за каждый тест с верными строками, причиной и итогом. Цель — 6 из 6. / Award one point per case for the correct rows, reason and ending stock. Aim for 6 out of 6.

</details>
