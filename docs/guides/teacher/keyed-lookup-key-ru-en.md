# Какие данные нужны для ответа? / What information does the answer need?

## Только преподавателю / Instructor only

Выдавайте только ученический файл. Открытый ключ не обеспечивает защищённых экзаменационных условий. При преждевременном раскрытии ответов самостоятельность затронутой работы не оценивается.

Share only the learner file. A public answer key does not provide secure exam conditions. Early disclosure prevents independent assessment of the affected work.

Все примеры вымышлены. Очки правил из шести или четырёх учитываются отдельно от оценки работы ученика из двенадцати.

All examples are fictional. Rule scores out of six or four are separate from the learner's assessment out of twelve.

## 1. Вычисление результатов / Calculating results

LOOKUP возвращает требуемое значение или MISS. FIRST выбирает первое число. SUM складывает числа списка.

LOOKUP returns the requested value or MISS. FIRST takes the first number. SUM adds the numbers in the list.

| № | Список / List | Запрос / Query | LOOKUP | FIRST | SUM |
|---|---|---|---|---|---|
| 1 | `[A7 B2]` | A | 7 | 7 | 9 |
| 2 | `[A7 B2]` | B | 2 | 7 | 9 |
| 3 | `[B2 A7]` | A | 7 | 2 | 9 |
| 4 | `[B2 A7]` | B | 2 | 2 | 9 |
| 5 | `[C9 A7 B2]` | A | 7 | 9 | 18 |
| 6 | `[C9 A7 B2]` | D | MISS | 9 | 18 |

Суммы / Sums — `7 + 2 = 9`, `2 + 7 = 9`, `9 + 7 + 2 = 18`.

| Правило / Rule | Строки совпадения / Matching rows | Очки / Score |
|---|---|---:|
| LOOKUP | 1, 2, 3, 4, 5, 6 | 6/6 |
| FIRST | 1, 4 | 2/6 |
| SUM | Нет / None | 0/6 |

MISS — отдельный правильный ответ в строке 6. Эта строка входит в знаменатель.

MISS is a distinct correct answer in row 6. This row counts in the denominator.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за правильный столбец LOOKUP. / 1 for the correct LOOKUP column.
- 1.2 — 1 за правильный столбец FIRST. / 1 for the correct FIRST column.
- 1.3 — 1 за правильный столбец SUM. / 1 for the correct SUM column.
- 1.4 — 1 за три итога и номера совпадений FIRST. / 1 for all three scores and the FIRST matching rows.

## 2. Сравнение случаев / Comparing cases

### 2.1. Строки / Rows 1 and 2

Список одинаковый, запрос меняется с A на B. LOOKUP меняется с 7 на 2. FIRST остаётся 7, SUM остаётся 9.

The list is unchanged and the query changes from A to B. LOOKUP changes from 7 to 2. FIRST remains 7 and SUM remains 9.

### 2.2. Строки / Rows 1 and 3

Целые пары поменялись местами. LOOKUP остаётся 7, SUM остаётся 9, FIRST меняется с 7 на 2. Связь каждого ключа с числом сохранена.

Complete pairs change places. LOOKUP remains 7, SUM remains 9 and FIRST changes from 7 to 2. Each key retains its value.

### 2.3. Добавление записи и отсутствие ключа / Adding a pair and testing a missing key

Строки 1 и 5. LOOKUP остаётся 7, FIRST меняется с 7 на 9, SUM с 9 на 18. Одновременно изменились длина и позиции, поэтому их отдельное влияние этим сравнением не установлено.

Rows 1 and 5. LOOKUP remains 7, FIRST changes from 7 to 9 and SUM from 9 to 18. Length and positions change together, so this comparison does not isolate their individual effects.

Строки 5 и 6. Список сохранён, запрос изменён с A на отсутствующий D. LOOKUP возвращает MISS. FIRST и SUM сохраняют 9 и 18. Проверен один отсутствующий ключ.

Rows 5 and 6. The list stays fixed and the query changes from A to the absent D. LOOKUP returns MISS. FIRST and SUM remain 9 and 18. Only one missing key was tested.

### 2.4. Правило только по запросу / Query-only rule

Возможное правило / One possible rule

- A → 7
- B → 2
- Иначе / Otherwise → MISS

Оно получает 6/6. Хотя C есть в списке, запрос C в основной шестёрке отсутствует.

It scores 6/6. Although C appears in a list, none of the six queries asks for C.

В Y = `[A2 B7]` по запросу A правило выдаёт 7, правильный ответ 2. Числа перепривязаны к ключам. Простая перестановка целых пар этого не делает.

For Y = `[A2 B7]` and query A, the rule returns 7 while the correct answer is 2. The values have been reassigned to the keys. Reordering complete pairs would preserve those assignments.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за сравнение запроса и трёх результатов. / 1 for comparing the query and all three outputs.
- 2.2 — 1 за объяснение перестановки и результатов. / 1 for explaining the reordering and its outcomes.
- 2.3 — 1 за оба сравнения и их ограничения. / 1 for both comparisons and their limitations.
- 2.4 — 1 за правило с 6/6 и объяснение ошибки на Y. / 1 for a rule scoring 6/6 and an explanation of its failure on Y.

## 3. Доступная информация / Available information

### 3.1. Четыре случая / Four cases

X = `[A7 B2]`, Y = `[A2 B7]`.

Обе суммы равны 9. / Both sums equal 9.

| Список / List | Запрос / Query | Видимый вход / Visible input | Нужный ответ / Required answer |
|---|---|---|---:|
| X | A | (A, 9) | 7 |
| X | B | (B, 9) | 2 |
| Y | A | (A, 9) | 2 |
| Y | B | (B, 9) | 7 |

### 3.2. Точный максимум / Exact maximum

Для входа `(A, 9)` требуются два разных результата, 7 и 2. Детерминированное правило может угадать максимум один из них. То же верно для `(B, 9)`.

The input `(A, 9)` requires two different outputs, 7 and 2. A deterministic rule can get at most one of them right. The same holds for `(B, 9)`.

Верхняя граница / Upper bound — `1 + 1 = 2` из / out of 4.

Правило «всегда 7» правильно отвечает для X с A и Y с B. Оно достигает границы. Точный максимум равен **2/4**.

The rule “always return 7” is correct for X with A and Y with B. It reaches the bound. The exact maximum is **2/4**.

### 3.3. Дополнительное значение / An additional value

В каждом списке ровно два ключа. / Each list contains exactly two keys.

- Запрос A / Query A → `value_A`
- Запрос B / Query B → `sum − value_A`

| Случай / Case | value_A | Правильное правило / Correct rule | Всегда value_A / Always value_A |
|---|---:|---|---:|
| X, A | 7 | 7 | 7 |
| X, B | 7 | 9 − 7 = 2 | 7 |
| Y, A | 2 | 2 | 2 |
| Y, B | 2 | 9 − 2 = 7 | 2 |

Правильное правило получает **4/4**. Правило «всегда value_A» получает **2/4**, оба совпадения приходятся на запрос A.

The correct rule scores **4/4**. “Always return value_A” scores **2/4**, with both matches occurring on query A.

### 3.4. Границы вывода / Scope of the conclusion

Если каждому различимому входу соответствует единственный требуемый результат, для этих случаев существует правильное детерминированное правило. Конкретное выбранное правило всё равно может ошибаться.

If each distinct input corresponds to a single required output, a correct deterministic rule exists for these cases. A particular chosen rule can still make mistakes.

При неизвестных дополнительных данных нельзя автоматически сохранять предел 2/4. Дополнительная информация может позволить различить ранее одинаковые входы. Сначала нужно установить, что доступно правилу.

With unspecified additional information, the 2/4 limit cannot automatically be retained. Extra information may distinguish previously identical inputs. First establish what the rule can observe.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за четыре видимых входа и нужные ответы. / 1 for all four visible inputs and required outputs.
- 3.2 — 1 за доказательство предела и достигающий его пример. / 1 for proving the bound and giving a rule that reaches it.
- 3.3 — 1 за правильное правило, вычисления и оба результата из четырёх. / 1 for the correct rule, calculations and both scores out of four.
- 3.4 — 1 за объяснение различимости, выбора правила и ограничения при неизвестных данных. / 1 for explaining distinguishability, rule choice and the limitation with unknown inputs.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Каждый полностью выполненный пункт приносит один балл. Принимаются эквивалентные обоснования и правила, удовлетворяющие условиям.

Each fully completed item earns one point. Accept equivalent reasoning and rules that satisfy the stated conditions.

Выводы относятся только к заданным бумажным примерам и правилам.

The conclusions apply only to the specified paper examples and rules.
