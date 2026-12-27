# Можно ли ещё использовать отчёт? / Can we still use the report?

## Лист участника / Participant worksheet

Бумажное задание для взрослых. Все данные и правила вымышлены. Время указано в UTC в пределах одного дня.

A paper exercise for adults. All data and rules are fictional. Times are in UTC on a single day.

Отчёт P-4 выпущен в **14:40:00**. В нём три ряда наблюдений за температурой. Для каждого ряда указаны минуты после 14:00, секунды равны нулю.

Report P-4 was issued at **14:40:00**. It contains three temperature observation series. Each number is a minute after 14:00, with seconds set to zero.

| Ряд / Series | Минуты / Minutes |
|---|---|
| R | 04, 16, 25, 34 |
| S | 00, 19, 25, 35 |
| T | 05, 12, 19, 30 |

## Как принять решение / Decision rules

Каждая карточка — отдельная попытка использовать один ряд. Копию открыли в 14:41:00. В момент I стало известно, совпадает ли **вся копия** с эталоном P-4. После проверки копия не меняется. U — момент решения об использовании ряда.

Each card represents a separate attempt to use one series. The copy was opened at 14:41:00. At I, the result of comparing the **entire copy** with reference P-4 became available. The copy stays unchanged after the check. U is the time of the decision to use the series.

1. При несовпадении (×) запишите STOP и прочерки во всех полях расчёта. При совпадении (✓) выполните все три проверки для указанного ряда.

   On a mismatch (×), record STOP and put dashes in all calculation fields. On a match (✓), complete all three checks for the specified series.

2. **Возраст.** В момент U после проверки копии вычислите, сколько секунд прошло с выпуска отчёта. Допустимо от 0 до 300 секунд включительно.

   **Age.** At U, after checking the copy, calculate the seconds since the report was issued. The allowed range is 0 to 300 seconds inclusive.

3. **Покрытие.** В каждом из четырёх интервалов должна быть хотя бы одна отметка. Границы в минутах — `[00,10)`, `[10,20)`, `[20,30)`, `[30,40)`. Левая граница входит, правая исключена.

   **Coverage.** Each of the four intervals must contain at least one observation. The minute intervals are `[00,10)`, `[10,20)`, `[20,30)`, `[30,40)`. Include the left endpoint and exclude the right.

4. **Пауза.** Между соседними отметками должно проходить не более 12 минут. До первой и после последней отметки паузы не измеряйте.

   **Gap.** Adjacent observations must be at most 12 minutes apart. Ignore the time before the first and after the last observation.

При совпадении копии поставьте PASS, если все три проверки пройдены, иначе FAIL.

For a matching copy, record PASS if all three checks pass and FAIL otherwise.

| Карточка / Card | Копия / Copy | Ряд / Series | I | U |
|---|---|---|---|---|
| A | ✓ | R | 14:44:55 | 14:45:00 |
| B | ✓ | R | 14:45:01 | 14:45:03 |
| C | ✓ | R | 14:44:55 | 14:45:01 |
| D | ✓ | S | 14:43:00 | 14:44:00 |
| E | ✓ | T | 14:43:00 | 14:44:00 |
| F | × | R | 14:43:00 | 14:44:00 |

## Ваши решения / Your decisions

Впишите каждое значение и рядом ✓ или × по его собственному правилу. В последнем столбце запишите итог и причину.

Enter each value and mark it ✓ or × against its own rule. In the last column, give the decision and the reason.

| Карточка / Card | Возраст, с / Age, s | Интервалы / Bins | Макс. пауза, мин / Max gap, min | Итог и причина / Decision and reason |
|---|---|---|---|---|
| A | | | | |
| B | | | | |
| C | | | | |
| D | | | | |
| E | | | | |
| F | | | | |

1. Для каких карточек итог изменится, если смотреть на возраст при открытии? А если в момент I?

   Which decisions change if you check age at opening? Which change if you check it at I?

2. Гарантирует ли полное покрытие соблюдение предела паузы? Гарантирует ли соблюдение предела паузы полное покрытие? Обоснуйте оба ответа примерами из карточек.

   Does complete coverage guarantee that the gap limit is met? Does meeting the gap limit guarantee complete coverage? Justify both answers using the cards.
