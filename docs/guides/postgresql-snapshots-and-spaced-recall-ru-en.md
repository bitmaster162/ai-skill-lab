# Что увидит второй SELECT? / What will the second SELECT see?

**Практикум на бумаге · Paper exercise** — PostgreSQL 18 · Py-FSRS 6.3.4

## RU · Два чтения одной строки

В учебной типографии числится 1000 листов бумаги. Две сессии работают с одной и той же строкой. Рассмотрите каждый уровень изоляции отдельно, каждый раз начиная с 1000.

1. Сессия A начинает транзакцию с выбранным уровнем изоляции. Первой командой после `BEGIN` она выполняет обычный `SELECT` и видит 1000.
2. Сессия B в своей транзакции меняет число на 800 и завершает `COMMIT` до начала второго чтения A.
3. В той же транзакции A повторяет тот же `SELECT`. Сама A ничего не меняет. Оба запроса без `FOR UPDATE` и `FOR SHARE`. Других изменений нет.

Запишите оба значения для каждого уровня и свою уверенность в ответе от 0 до 100%. Когда определяется снимок данных, который видит второй запрос? Только после записи откройте решение 1.

**Повторение.** Разберите ответ и отметьте время разбора. Через 72 часа без подсказок ответьте снова и сохраните обе попытки. Затем откройте задание 2. Интервал выбран для упражнения. Если видели подсказку, отметьте это отдельно.

## EN · Reading the same row twice

A fictional print shop has 1000 sheets of paper. Two sessions access the same row. Consider each isolation level separately, starting each time with 1000.

1. Session A starts a transaction at the chosen isolation level. Its first statement after `BEGIN` is a plain `SELECT` that returns 1000.
2. In a separate transaction, session B changes the count to 800 and finishes `COMMIT` before A starts its second read.
3. A repeats the same `SELECT` in its original transaction. A makes no writes. Both reads omit `FOR UPDATE` and `FOR SHARE`. No other changes occur.

Record both values and your confidence from 0 to 100% for each isolation level. When is the snapshot used by the second query established? Open answer 1 only after writing your predictions.

**Spaced review.** Study the answer and record the review time. After 72 hours, answer again without hints and keep both attempts. Then open task 2. The interval was chosen for this exercise. Record any hints separately.

## 1 · Ваши ответы / Your predictions

| Уровень / Level | Сразу / First pair | Уверенность / Confidence | Через 72 ч / Pair after 72 h | Уверенность / Confidence |
|---|---|---|---|---|
| `READ COMMITTED` | ___ → ___ | ___% | ___ → ___ | ___% |
| `REPEATABLE READ` | ___ → ___ | ___% | ___ → ___ | ___% |

<details>
<summary>2 · Измените порядок событий / Change the event order</summary>

**RU.** Теперь B фиксирует 800 после `BEGIN` сессии A, но до её первого `SELECT`. До этого чтения A не выполняет других команд. Что покажут оба чтения при каждом уровне изоляции? Объясните ответ до сверки.

**EN.** Now B commits 800 after A’s `BEGIN` but before A’s first `SELECT`. A runs no intervening statements. What will both reads return at each isolation level? Explain your answer before checking.

</details>

## Решения / Answer keys

<details>
<summary>1 · Два снимка или один? / Two snapshots or one?</summary>

| Уровень / Level | Ответ / Answer | Почему / Why |
|---|---|---|
| `READ COMMITTED` | `1000 → 800` | У каждого из двух запросов свой снимок. К началу второго изменение B зафиксировано. / Each statement gets a fresh snapshot. B has committed by the start of the second read. |
| `REPEATABLE READ` | `1000 → 1000` | Первый `SELECT` задаёт снимок до фиксации B. Второй использует тот же снимок. / The first `SELECT` establishes the snapshot before B commits. The second uses that same snapshot. |

**RU.** Дайте по одному баллу за каждую верную пару. Оцените каждую попытку отдельно по шкале от 0 до 2. Например, ответ `1000 → 800` в обеих строках при уверенности 95% в каждой даёт 1/2.

**EN.** Award one point per correct pair. Score the first attempt and the delayed attempt separately, each out of 2. For example, predicting `1000 → 800` in both rows with 95% confidence in each earns 1/2.

</details>

<details>
<summary>2 · Проверка объяснения / Check your reasoning</summary>

**RU.** Оба уровня дают `800 → 800`. Для `REPEATABLE READ` важен момент начала первой команды, которая не управляет транзакцией. Здесь это первый `SELECT`, и B уже зафиксировала изменение. Оцените этот новый пример отдельно от повторения задания 1.

**EN.** Both levels give `800 → 800`. Under `REPEATABLE READ`, the snapshot is taken at the start of the first non-transaction-control statement. Here that is the first `SELECT`, after B has committed. Assess this new case separately from your second attempt at task 1.

</details>

## Одна карточка памяти / One memory card

**RU.** Сделайте карточку с одним вопросом. Какое число вернёт второй `SELECT` при `REPEATABLE READ` в задании 1? Предположим, что после последнего разбора у этой карточки стабильность `S = 4.2` дня. Прошло 72 часа без других повторений. Для параметров Py-FSRS 6.3.4 по умолчанию используем показатель `d` и число полных суток `t`. Через 71 час было бы `t = 2`. Знак `^` обозначает возведение в степень.

**EN.** Make a card with one question. What number does the second `SELECT` return under `REPEATABLE READ` in task 1? Assume this card had stability `S = 4.2` days after its last review. Exactly 72 hours have elapsed with no other reviews. With the Py-FSRS 6.3.4 defaults, use exponent `d` and elapsed whole days `t`. At 71 hours, `t` would be 2. The symbol `^` means exponentiation.

```text
d = -0.1542      S = 4.2      t = 3
F = 0.9^(1/d) - 1          ≈ 0.9803464944
R = (1 + F × t / S)^d      ≈ 0.921414
```

**RU.** Уверенность сообщает ученик. Правильность определяет сверка с ключом. `R ≈ 92,14%` — оценка вероятности вспомнить правильный ответ на одну карточку, вычисленная до попытки. По этой оценке нельзя определить, освоена ли тема. Даже рост балла во второй попытке сам по себе не доказывает, что причиной был интервал повторения.

**EN.** The learner reports confidence. Checking against the key establishes correctness. `R ≈ 92.14%` is the model’s estimate, made before the attempt, of the probability of correctly recalling one card. It cannot establish mastery of the topic. Even a higher second score alone cannot show that spacing caused the improvement.

## Источники / Sources

- [PostgreSQL 18 · Transaction Isolation, §§13.2.1–13.2.2](https://www.postgresql.org/docs/18/transaction-iso.html)
- Py-FSRS 6.3.4 · [Default parameters](https://github.com/open-spaced-repetition/py-fsrs/blob/cb8b14e5157d14e7f8e448be2e5cbb933197ff6c/fsrs/scheduler.py#L31-L54) · [Decay and factor](https://github.com/open-spaced-repetition/py-fsrs/blob/cb8b14e5157d14e7f8e448be2e5cbb933197ff6c/fsrs/scheduler.py#L165-L188) · [Retrievability and elapsed days](https://github.com/open-spaced-repetition/py-fsrs/blob/cb8b14e5157d14e7f8e448be2e5cbb933197ff6c/fsrs/scheduler.py#L210-L234)
