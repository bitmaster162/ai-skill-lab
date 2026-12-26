# Точность и полнота при неизвестных метках / Precision and recall with missing labels

## Ключ преподавателя / Teacher key

Для самостоятельной работы выдавайте только ученический лист. Ключ открыт. Предварительный просмотр ответов исключает независимую оценку.

Distribute only the worksheet for independent work. The key is public. Seeing answers in advance prevents independent assessment.

## 1. Открытые карточки / Revealed cards

**1.1.** Группы / Groups

| Группа / Group | ID | Число / Count |
|---|---|---:|
| TP | a, f, j | 3 |
| FP | c | 1 |
| FN | d, i | 2 |
| TN | b, g, k, m | 4 |
| U+ | e | 1 |
| U− | h, l | 2 |

Проверка / Check — 3 + 1 + 2 + 4 + 1 + 2 = 13.

**1.2.** Матрица известных меток / Known-label matrix

| Прогноз / Prediction | Метка 1 / Actual 1 | Метка 0 / Actual 0 | Всего / Total |
|---|---:|---:|---:|
| 1 | 3 | 1 | 4 |
| 0 | 2 | 4 | 6 |
| Всего / Total | 5 | 5 | 10 |

Доля открытых карточек / Revealed fraction — **10/13**.

**1.3.** Две ошибки / Two errors

| Способ / Method | TP | FP | FN | TN |
|---|---:|---:|---:|---:|
| Все ? в TN / All ? assigned to TN | 3 | 1 | 2 | 7 |
| Все ? заменены на 0 / All ? replaced with 0 | 3 | 2 | 2 | 6 |

Первый способ нарушает распределение прогнозов. У e прогноз 1, поэтому e никогда не может оказаться в TN. У h и l метки ещё неизвестны.

The first method breaks the prediction counts. Card e has prediction 1 and can never be TN. The labels of h and l remain unknown.

Второй способ объявляет все три оборота пустыми. Вариант 000 возможен, но подтверждающих наблюдений нет.

The second method assumes all three hidden backs are blank. The completion 000 is possible but unverified.

**1.4.** Метрики известных меток / Known-label metrics

- Precision = 3 / (3 + 1) = **3/4**
- Recall = 3 / (3 + 2) = **3/5**

Обе дроби описывают десять открытых карточек. Метрики полной колоды ещё не установлены.

Both fractions describe the ten revealed cards. The full-deck metrics remain undetermined.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за правильное распределение всех 13 ID. / 1 for assigning all 13 IDs correctly.
- 1.2 — 1 за четыре ячейки матрицы и долю 10/13. / 1 for the four matrix cells and the fraction 10/13.
- 1.3 — 1 за оба набора чисел и объяснение обеих ошибок. / 1 for both sets of counts and explanations of both errors.
- 1.4 — 1 за обе дроби с верными подстановками. / 1 for both fractions with correct substitutions.

## 2. Все возможные заполнения / All possible completions

**2.1.** Полная матрица / Complete matrix

Карточка e добавляет x к TP и 1 − x к FP. Карточки h и l добавляют y к FN и 2 − y к TN.

Card e adds x to TP and 1 − x to FP. Cards h and l add y to FN and 2 − y to TN.

| Счёт / Count | Выражение / Expression |
|---|---|
| TP | 3 + x |
| FP | 2 − x |
| FN | 2 + y |
| TN | 6 − y |

- Precision = **(3 + x) / 5**
- Recall = **(3 + x) / (5 + x + y)**

Всегда пять положительных прогнозов. Число настоящих звёзд зависит от всех трёх скрытых меток.

There are always five positive predictions. The actual number of stars depends on all three hidden labels.

**2.2.** Восемь заполнений / Eight completions

| e h l | TP | FP | FN | TN | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| 000 | 3 | 2 | 2 | 6 | 3/5 | 3/5 |
| 001 | 3 | 2 | 3 | 5 | 3/5 | 3/6 |
| 010 | 3 | 2 | 3 | 5 | 3/5 | 3/6 |
| 011 | 3 | 2 | 4 | 4 | 3/5 | 3/7 |
| 100 | 4 | 1 | 2 | 6 | 4/5 | 4/6 |
| 101 | 4 | 1 | 3 | 5 | 4/5 | 4/7 |
| 110 | 4 | 1 | 3 | 5 | 4/5 | 4/7 |
| 111 | 4 | 1 | 4 | 4 | 4/5 | 4/8 |

В каждой строке TP + FP + FN + TN = 13.

Every row satisfies TP + FP + FN + TN = 13.

**2.3.** Достижимые границы / Attainable bounds

| Метрика / Metric | Минимум / Minimum | Максимум / Maximum |
|---|---|---|
| Precision | 3/5 при / when e = 0 | 4/5 при / when e = 1 |
| Recall | 3/7 при / at 011 | 4/6 = 2/3 при / at 100 |

Оба порога достигаются одновременно только при **100**. Здесь precision = 4/5 и recall = 2/3.

Both thresholds are met simultaneously only at **100**. Here precision = 4/5 and recall = 2/3.

Одна подходящая тройка из восьми не даёт основания назначить вероятность 1/8. У нас нет сведений о том, как часто встречается каждая тройка.

One qualifying triple out of eight does not establish a probability of 1/8. We have no information about how often each triple occurs.

**2.4.** Какие карточки открыть / Which cards to reveal

Для precision достаточно и необходимо открыть **e**. Только её метка меняет числитель при постоянном знаменателе 5.

For precision, revealing **e** is necessary and sufficient. Only its label changes the numerator while the denominator stays at 5.

Для точного recall нужно открыть **e, h, l**. Сравните в таблице пары строк, различающиеся одной меткой. Изменение e меняет и числитель, и знаменатель, сохраняя между ними положительную разницу. Изменение h или l меняет только знаменатель. В каждом случае дробь меняется.

Exact recall requires revealing **e, h, l**. Compare rows that differ in one label. Flipping e changes both numerator and denominator, keeping a positive gap between them. Flipping h or l changes only the denominator. Each flip changes the fraction.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за вывод четырёх выражений и обеих формул. / 1 for deriving all four counts and both formulas.
- 2.2 — 1 за восемь строк с правильными числами и дробями. / 1 for eight rows with correct counts and fractions.
- 2.3 — 1 за границы с условиями, тройку 100 и объяснение, почему вероятность неизвестна. / 1 for the bounds and conditions, triple 100 and why its probability is unknown.
- 2.4 — 1 за оба необходимых набора карточек с обоснованием. / 1 for both required sets of cards with justification.

## 3. Ноль или неопределённость? / Zero or undefined?

| Пункт / Item | Колода / Deck | TP | FP | FN | TN | Precision | Recall |
|---|---|---:|---:|---:|---:|---|---|
| **3.1.** | A | 0 | 0 | 1 | 1 | 0/0 → — | 0/1 = 0 |
| **3.2.** | B | 0 | 1 | 0 | 1 | 0/1 = 0 | 0/0 → — |
| **3.3.** | C | 0 | 0 | 0 | 2 | 0/0 → — | 0/0 → — |

**3.4.** Различие / Distinction

Нулевая метрика имеет положительный знаменатель и нулевой числитель. В A есть одна звезда, которую пропустили. Поэтому recall равна 0.

A zero metric has a positive denominator and a zero numerator. Deck A has one star that was missed. Its recall is therefore 0.

При нулевом знаменателе нужная группа пуста. В A нет положительных прогнозов, поэтому precision не определена. В C обе группы пусты.

With a zero denominator, the relevant group is empty. Deck A has no positive predictions, so precision is undefined. In C both groups are empty.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за обе подстановки для A и результаты —, 0. / 1 for both substitutions for A and results —, 0.
- 3.2 — 1 за обе подстановки для B и результаты 0, —. / 1 for both substitutions for B and results 0, —.
- 3.3 — 1 за обе подстановки для C и два тире. / 1 for both substitutions for C and two dashes.
- 3.4 — 1 за объяснение знаменателей и по одному примеру каждого случая. / 1 for explaining the denominators and giving one example of each case.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Принимайте равные дроби и равнозначные объяснения. Все выводы относятся только к заданным колодам.

Accept equivalent fractions and explanations. All conclusions apply only to the specified decks.
