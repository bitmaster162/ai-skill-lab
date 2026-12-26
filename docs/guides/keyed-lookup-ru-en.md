# Какие данные нужны для ответа? / What information does the answer need?

## Лист ученика / Learner worksheet

**Цель.** Научиться определять, какие сведения позволяют найти правильный ответ и как проверить выбранное правило.

**Goal.** Learn to identify what information makes a correct answer possible and how to check a chosen rule.

Это бумажный опыт с вымышленными данными. Все вычисления выполняются вручную.

This is a paper exercise with fictional data. Do all calculations by hand.

## Правила / Rules

Запись `A7` обозначает пару `(A, 7)`. Буква — ключ, число — значение. Списки непустые, значения целые, каждый ключ встречается в списке не более одного раза.

`A7` represents the pair `(A, 7)`. The letter is the key and the number is its value. Lists are nonempty, values are integers and each key appears at most once per list.

Правильный ответ — значение запрошенного ключа. Если ключ отсутствует, правильный ответ `MISS`. Это отдельный символ, отличный от любого числа.

The correct answer is the value of the requested key. If the key is absent, the correct answer is `MISS`. This is a separate symbol distinct from every number.

| Правило / Rule | Что оно делает / What it does |
|---|---|
| LOOKUP | Ищет значение по ключу, при отсутствии возвращает MISS. / Finds the requested value or returns MISS if absent. |
| FIRST | Всегда возвращает первое число в списке, игнорируя запрос. / Always returns the first number in the list, ignoring the query. |
| SUM | Всегда возвращает сумму всех чисел, игнорируя запрос. / Always returns the sum of all numbers, ignoring the query. |

Каждое точное совпадение с правильным ответом приносит правилу одно очко. В основной части учитываются все шесть случаев, включая отсутствующий ключ.

Each exact match earns the rule one point. All six cases count in the main exercise, including the missing-key case.

## 1. Вычислите результаты / Calculate the results

| № | Список / List | Запрос / Query | LOOKUP | FIRST | SUM |
|---|---|---|---|---|---|
| 1 | `[A7 B2]` | A | `____` | `____` | `____` |
| 2 | `[A7 B2]` | B | `____` | `____` | `____` |
| 3 | `[B2 A7]` | A | `____` | `____` | `____` |
| 4 | `[B2 A7]` | B | `____` | `____` | `____` |
| 5 | `[C9 A7 B2]` | A | `____` | `____` | `____` |
| 6 | `[C9 A7 B2]` | D | `____` | `____` | `____` |

**1.1.** Заполните столбец LOOKUP. / Complete the LOOKUP column.

**1.2.** Заполните столбец FIRST. / Complete the FIRST column.

**1.3.** Заполните столбец SUM. / Complete the SUM column.

**1.4.** Подсчитайте очки каждого правила из шести. Укажите номера строк, где FIRST дал правильный ответ.

Calculate each rule's score out of six. List the rows where FIRST gave the correct answer.

LOOKUP `____/6` · FIRST `____/6` · SUM `____/6`

Строки FIRST / FIRST rows — `_______________________`

## 2. Что изменилось? / What changed?

**2.1.** Сравните строки 1 и 2. Что изменилось во входных данных и в результатах трёх правил?

Compare rows 1 and 2. What changed in the inputs and the outputs of the three rules?

`________________________________________________________`

**2.2.** Сравните строки 1 и 3. Как перестановка целых пар повлияла на результаты?

Compare rows 1 and 3. How did reordering complete pairs affect the results?

`________________________________________________________`

**2.3.** Сравните строки 1 и 5. Добавление C9 меняет одновременно длину списка и позиции прежних пар. Затем сравните строки 5 и 6, где меняется запрос и запрошенный D отсутствует. Опишите результаты и ограничения этих сравнений.

Compare rows 1 and 5. Adding C9 changes both the list length and the positions of the original pairs. Then compare rows 5 and 6, where the query changes and the requested D is absent. Describe the results and the limits of these comparisons.

`________________________________________________________`

`________________________________________________________`

**2.4.** Придумайте правило, которое получает только запрошенный ключ и правильно отвечает во всех шести строках без чтения списка.

Invent a rule that receives only the requested key and answers all six rows correctly without reading the list.

Правило / Rule — `_____________________________________`

Для отдельной проверки используйте два списка вне основного счёта.

For a separate check outside the main score, use these two lists.

- X = `[A7 B2]`
- Y = `[A2 B7]`

В Y изменена привязка чисел к ключам. Порядок ключей сохранён.

In Y, the values assigned to the keys have changed. The key order is unchanged.

Проверьте своё правило на Y с запросом A. Сравните его ответ с правильным и объясните результат.

Test your rule on Y with query A. Compare its answer with the correct one and explain the result.

`________________________________________________________`

## 3. Что доступно правилу? / What can the rule see?

Отдельный опыт состоит ровно из четырёх случаев. Каждый список X и Y проверяется по одному разу с запросами A и B. Других ключей нет.

This separate exercise has exactly four cases. Each list, X and Y, is tested once with query A and once with query B. There are no other keys.

Вы видите списки. Правилу доступны только `(запрос, сумма)`. Оно не видит название списка, номер строки, историю или дополнительные сведения. Правило детерминировано — одинаковый вход всегда даёт одинаковый ответ.

You can see the lists. The rule receives only `(query, sum)`. It cannot see the list name, row number, history or additional information. The rule is deterministic — identical inputs always produce identical outputs.

**3.1.** Заполните видимые входы правила и нужные ответы. / Complete the rule's visible inputs and the required answers.

| Список для вас / List you see | Запрос / Query | Вход правила / Rule input | Нужный ответ / Required answer |
|---|---|---|---|
| X `[A7 B2]` | A | `________` | `____` |
| X `[A7 B2]` | B | `________` | `____` |
| Y `[A2 B7]` | A | `________` | `____` |
| Y `[A2 B7]` | B | `________` | `____` |

**3.2.** Каков максимум правильных ответов из четырёх? Обоснуйте предел и приведите правило, которое его достигает.

What is the maximum number of correct answers out of four? Justify the limit and give a rule that achieves it.

`________________________________________________________`

**3.3.** Добавьте ко входу `value_A` — значение ключа A. Предложите правильное правило для обоих запросов. Сравните его с правилом «всегда возвращать value_A». Подсчитайте результаты каждого из четырёх случаев для обоих правил.

Add `value_A`, the value assigned to A, to the input. Propose a correct rule for both queries. Compare it with the rule “always return value_A”. Calculate the outcomes of all four cases for both rules.

Ваше правило / Your rule — `____________________________`

Результаты / Outputs — `_______________________________`

Очки / Scores — `____/4` и / and `____/4`

**3.4.** Чем возможность восстановить ответ отличается от правильности выбранного правила? Можно ли сохранить прежний предел, если неизвестно, какие дополнительные сведения доступны?

How does being able to recover an answer differ from using a correct rule? Can you retain the earlier limit if the available additional information is unknown?

`________________________________________________________`

`________________________________________________________`

**Конец ученического листа / End of learner worksheet**
