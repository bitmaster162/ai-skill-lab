# Какие даты примет Python? / Which dates will Python accept?

## Задание · RU

Две команды импортируют даты из таблицы. Одна использует Python 3.10, другая — 3.11. Обе передают исходную строку в `datetime.date.fromisoformat()` без предварительной обработки. ИИ утверждает, что результат всегда одинаков. Проверьте это на бумаге.

1. Скопируйте таблицу A. Для каждой версии запишите полученную дату в виде `YYYY-MM-DD` или `×`, если метод не принимает строку. Ставьте `?`, если не уверены. Код не запускайте.
2. Сохраните первую попытку. Какой строкой можно проверить утверждение ИИ? Что уточнить, если версия Python неизвестна?
3. Откройте только ключ A. Разберите одну ошибку или объясните самый трудный ответ. Закройте ключ.
4. На следующий день без подсказок запишите по памяти правило для каждой версии. Затем откройте набор B, заполните его и только после этого сверьтесь с ключом B.

## Worksheet · EN

Two teams import dates from a spreadsheet. One uses Python 3.10 and the other uses 3.11. Both supply the original string to `datetime.date.fromisoformat()`. An AI assistant says the results are always identical. Check that claim on paper.

1. Copy table A. For each version, write the resulting date as `YYYY-MM-DD` or `×` if the method rejects the string. Mark uncertainty with `?`. Do not run code.
2. Keep your first attempt. Which row could test the AI’s claim? What would you ask if the Python version were unknown?
3. Open key A only. Review one mistake or explain the hardest answer. Close the key.
4. The next day, recall each version’s rule in writing without hints. Then open set B, fill it in and check key B only after you finish.

## A · Первая попытка / First attempt

| Строка / Input | Python 3.10 | Python 3.11 |
|---|---|---|
| `2019-12-04` | | |
| `20191204` | | |
| `2021-W01-1` | | |
| `2019-12` | | |
| `2019-338` | | |

<details>
<summary>B · Контроль на следующий день / Next-day check</summary>

| Строка / Input | Python 3.10 | Python 3.11 |
|---|---|---|
| `2022-11` | | |
| `2021-W01-2` | | |
| `20221109` | | |
| `2022-313` | | |
| `2022-11-09` | | |

</details>

## Ключи для самопроверки / Answer keys

<details>
<summary>Ключ A / Key A</summary>

| Строка / Input | Python 3.10 | Python 3.11 |
|---|---|---|
| `2019-12-04` | `2019-12-04` | `2019-12-04` |
| `20191204` | × | `2019-12-04` |
| `2021-W01-1` | × | `2021-01-04` |
| `2019-12` | × | × |
| `2019-338` | × | × |

**RU.** В 3.10 нужна полная календарная дата `YYYY-MM-DD`. В 3.11 можно также записать дату без дефисов или указать год, номер недели ISO и день недели. Строки 2 и 3 опровергают утверждение ИИ. Первая неделя ISO 2021 года началась в понедельник 4 января. В обеих версиях исключены год с месяцем без дня и запись с порядковым днём года. Если версия неизвестна, оставьте зависимый от неё ответ открытым и уточните версию Python у команды импорта.

**EN.** Python 3.10 requires a full calendar date in `YYYY-MM-DD` form. Python 3.11 also accepts compact calendar dates and dates given as ISO year, week and weekday. Rows 2 and 3 disprove the AI’s claim. ISO week 1 of 2021 began on Monday, 4 January. Both versions reject year-month inputs and ordinal dates. If the version is unknown, leave version-dependent answers open and ask which Python version the import team uses.

</details>

<details>
<summary>Ключ B / Key B</summary>

| Строка / Input | Python 3.10 | Python 3.11 |
|---|---|---|
| `2022-11` | × | × |
| `2021-W01-2` | × | `2021-01-05` |
| `20221109` | × | `2022-11-09` |
| `2022-313` | × | × |
| `2022-11-09` | `2022-11-09` | `2022-11-09` |

**RU.** День 2 той же недели ISO — вторник, 5 января. В строке 4 число `313` обозначает порядковый день года.

**EN.** Day 2 of the same ISO week is Tuesday, 5 January. In row 4, `313` denotes the ordinal day of the year.

</details>

**Оценка.** За точную дату или верный `×` дайте 1 балл. Ошибка, пропуск и `?` дают 0. Запишите A и B отдельно, каждый из 10. Разница баллов сама по себе не устанавливает причину изменения.

**Scoring.** Give 1 point for an exact date or a correct `×`. An error, blank or `?` scores 0. Record A and B separately out of 10 each. A score difference alone cannot establish what caused the change.

**Основа ключей / Basis for the keys.** [Python 3.10 · date.fromisoformat](https://docs.python.org/3.10/library/datetime.html#datetime.date.fromisoformat) · [Python 3.11 · date.fromisoformat](https://docs.python.org/3.11/library/datetime.html#datetime.date.fromisoformat)

Ответы выведены из документации без запуска Python. / The answers were derived from the documentation without running Python.
