# Точность и полнота при неизвестных метках / Precision and recall with missing labels

## Лист ученика / Student worksheet

В вымышленной игре наклейка на лицевой стороне карточки предсказывает, есть ли звезда на обороте. Проверьте прогнозы на бумаге. Отдельный ключ открыт. Посмотрите его после решения.

In a fictional game, a sticker on the front of a card predicts whether there is a star on the back. Check the predictions on paper. The separate answer key is public. Read it after solving the exercise.

### Карточки / Cards

- 1 — звезда есть. Положительный класс. / A star is present. Positive class.
- 0 — звезды нет. Отрицательный класс. / No star is present. Negative class.
- ? — оборот пока скрыт. Истинная метка равна 0 или 1. / The back is hidden. Its actual label is either 0 or 1.

| ID | Прогноз / Prediction | Оборот / Actual label |
|---|---:|---:|
| a | 1 | 1 |
| b | 0 | 0 |
| c | 1 | 0 |
| d | 0 | 1 |
| e | 1 | ? |
| f | 1 | 1 |
| g | 0 | 0 |
| h | 0 | ? |
| i | 0 | 1 |
| j | 1 | 1 |
| k | 0 | 0 |
| l | 0 | ? |
| m | 0 | 0 |

### Как считать / Counting rules

Строки матрицы обозначают прогноз, столбцы — известную истинную метку.

Matrix rows represent predictions and columns represent known actual labels.

| Прогноз / Prediction | Метка 1 / Actual 1 | Метка 0 / Actual 0 |
|---|---|---|
| 1 | TP — верное обнаружение / True positive | FP — ложное обнаружение / False positive |
| 0 | FN — пропуск / False negative | TN — верное отрицание / True negative |

Неизвестные метки учитывайте отдельно от матрицы.

Keep unknown labels outside the matrix.

- U+ — прогноз 1, метка неизвестна. / Prediction 1, label unknown.
- U− — прогноз 0, метка неизвестна. / Prediction 0, label unknown.

**Точность / Precision = TP / (TP + FP)**

Среди карточек с прогнозом звезды какая доля действительно имеет звезду?

Among cards predicted to have a star, what fraction actually have one?

**Полнота / Recall = TP / (TP + FN)**

Среди карточек со звездой какую долю удалось обнаружить?

Among cards that actually have a star, what fraction were detected?

При нулевом знаменателе ставьте тире (—). Записывайте определённые значения дробями.

Use a dash (—) when the denominator is zero. Write defined values as fractions.

## 1. Открытые карточки / Revealed cards

**1.1.** Распределите ID по шести группам TP, FP, FN, TN, U+ и U−.

Assign the IDs to the six groups TP, FP, FN, TN, U+ and U−.

`______________________________`

**1.2.** Постройте числовую матрицу по открытым карточкам. Найдите долю открытых карточек во всей колоде.

Build the numerical matrix for revealed cards. Find the fraction of the entire deck that has been revealed.

`______________________________`

**1.3.** Сравните два ошибочных способа подсчёта. Первый относит все ? к TN. Второй заменяет все ? меткой 0. Для каждого запишите полученные TP, FP, FN, TN и объясните ошибку.

Compare two faulty counting methods. The first assigns every ? to TN. The second replaces every ? with label 0. Give the resulting TP, FP, FN, TN for each and explain the error.

`______________________________`

**1.4.** Вычислите precision и recall только по известным меткам. Покажите числители и знаменатели.

Calculate precision and recall using only known labels. Show the numerators and denominators.

`______________________________`

## 2. Все возможные заполнения / All possible completions

Прогнозы фиксированы. Записывайте тройки меток в порядке e, h, l. Возможны все сочетания нулей и единиц. Вероятности не заданы.

Keep the predictions fixed. Write each triple of labels in the order e, h, l. All binary combinations are possible. No probabilities are given.

**2.1.** Пусть x — метка e, а y — сумма меток h и l. Выведите через x и y четыре числа полной матрицы и обе метрики.

Let x be the label of e and y the sum of the labels of h and l. Express the four complete matrix counts and both metrics in terms of x and y.

`______________________________`

**2.2.** Составьте таблицу всех восьми троек. Для каждой укажите TP, FP, FN, TN, precision и recall.

Make a table of all eight triples. Give TP, FP, FN, TN, precision and recall for each one.

`______________________________`

**2.3.** Найдите минимум и максимум каждой метрики и условия их достижения. Когда обе метрики ≥ 2/3? Можно ли по таблице узнать вероятность этого события?

Find the minimum and maximum of each metric and when each occurs. When are both metrics ≥ 2/3? Can the table tell you the probability of that event?

`______________________________`

**2.4.** Можно открывать карточки по одной. Какие скрытые карточки необходимо и достаточно открыть для точного значения precision всей колоды? А для recall? Объясните оба ответа.

You may reveal cards individually. Which hidden cards are necessary and sufficient to determine exact precision for the full deck? What about recall? Explain both answers.

`______________________________`

## 3. Ноль или неопределённость? / Zero or undefined?

Рассмотрите три мини-колоды по отдельности. Все метки известны. Порядок в паре — (прогноз, истинная метка).

Consider each mini-deck separately. All labels are known. Each pair is written as (prediction, actual label).

| Колода / Deck | Карточки / Cards |
|---|---|
| A | (0,1), (0,0) |
| B | (1,0), (0,0) |
| C | (0,0), (0,0) |

Для каждой колоды запишите precision, затем recall. Покажите обе подстановки в формулы.

For each deck, give precision followed by recall. Show both substitutions into the formulas.

**3.1.** Колода A / Deck A

`______________________________`

**3.2.** Колода B / Deck B

`______________________________`

**3.3.** Колода C / Deck C

`______________________________`

**3.4.** Объясните разницу между нулевой метрикой и неопределённой метрикой. Приведите по одному примеру из мини-колод.

Explain the difference between a zero metric and an undefined metric. Give one example of each from the mini-decks.

`______________________________`

**Конец ученического листа / End of student worksheet**
