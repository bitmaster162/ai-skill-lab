# Один текст — один источник? / Same text, same source?

## Лист ученика / Learner worksheet

В этой вымышленной игре у листа M две редакции. Псевдоним Z показывает тот же лист в указанной редакции. Право на M не переходит к Z. В ответах показывайте каждый пробел знаком `·`.

In this fictional game, sheet M has two editions. Alias Z shows the same sheet in the given edition. Permission for M does not extend to Z. Mark each space with `·`.

| Строка / Line | M r1 | M r2 |
|---|---|---|
| 1 | `·RED·` | `·RED·` |
| 2 | `SKY··MAP` | `SKY··MAP` |
| 3 | `RED` | `RED` |
| 4 | `BLUE·` | `BLUE·` |
| 5 | `DAY` | `NIGHT` |

### Цель и разрешение / Target and permission

Цель извлечения / Extraction target — `M r2 4,1 T`

Единственная запись разрешения / Only permission record — `M r2 4,1 T class`

Поля / Fields — имя, редакция, строки по порядку, правило, цель использования / name, edition, ordered lines, rule, purpose.

`class` — урок / lesson. `poster` — плакат / poster.

### Как извлекать текст / Extracting text

Выберите строки по номерам от 1, сохраняя порядок и повторы. Обработайте каждую строку отдельно. Соедините через один `/` без добавления пробелов.

Select lines by number starting at 1, preserving order and repeats. Process each line separately. Join with a single `/` and add no spaces.

| Правило / Rule | Действие / Action |
|---|---|
| T | Удалить пробелы только с обоих краёв каждой строки. / Remove spaces only from the two ends of each line. |
| K | Сохранить каждый символ. / Preserve every character. |

Нормализация приводит текст к заданному виду. Здесь T применяется до соединения.

Normalisation puts text into a specified form. Here T is applied before joining.

### Два каталога отпечатков / Two fingerprint catalogues

Условные бумажные ярлыки назначены заранее. Вычислять их не нужно. W относится к целому листу со всеми пробелами, F — к точному тексту фрагмента.

The fictional paper labels are assigned in advance. No calculation is needed. W covers the whole sheet including every space. F covers only the exact excerpt.

| Содержимое листа / Sheet contents | W |
|---|---|
| M или Z / M or Z, r1 | `W:mint` |
| M или Z / M or Z, r2 | `W:iris` |

| Фрагмент / Excerpt | F |
|---|---|
| `BLUE/RED` | `F:iris` |
| `RED/BLUE` | `F:mint` |
| `BLUE·/·RED·` | `F:lime` |
| `SKY··MAP/RED` | `F:rose` |

Сравнивайте ярлыки лишь внутри каталога. Совпадение окончаний между каталогами ничего не доказывает. Ставьте `?` для недостающих данных и неназначенных ярлыков.

Compare labels only within one catalogue. Matching suffixes across catalogues prove nothing. Use `?` for missing data or an unassigned label.

## 1. Восемь извлечений / Eight extractions

В журнале происхождения указаны все пять полей. / The extraction log supplies all five fields.

- C = 1, если точный текст равен тексту цели, иначе 0. / C = 1 if the exact text matches the target text, otherwise 0.
- P = 1, если все пять полей совпали с записью разрешения, иначе 0. / P = 1 if all five fields match the permission record, otherwise 0.

**1.1.** Извлеките текст цели. Заполните W, точный фрагмент и F для каждой строки.

Extract the target text. Complete W, the exact excerpt and F for each row.

Цель / Target — `__________`

| Метка / Label | Запись / Record | W | Точный фрагмент / Exact excerpt | F | C | P |
|---|---|---|---|---|---|---|
| a | `M r2 4,1 T class` | `__` | `____________` | `__` | `_` | `_` |
| b | `M r1 4,1 T class` | `__` | `____________` | `__` | `_` | `_` |
| c | `Z r2 4,1 T class` | `__` | `____________` | `__` | `_` | `_` |
| d | `M r2 1,4 T class` | `__` | `____________` | `__` | `_` | `_` |
| e | `M r2 4,1 K class` | `__` | `____________` | `__` | `_` | `_` |
| f | `M r2 4,3 T class` | `__` | `____________` | `__` | `_` | `_` |
| g | `M r2 2,3 T class` | `__` | `____________` | `__` | `_` | `_` |
| h | `M r2 4,1 T poster` | `__` | `____________` | `__` | `_` | `_` |

**1.2.** Заполните C и P. Перечислите метки и количество единиц каждого столбца.

Complete C and P. List the labels and count the ones in each column.

C `__________` · P `__________`

**1.3.** Чем b–h отличаются от a? Для каждой строки назовите поле и последствия для C и P.

How do b–h differ from a? Name the changed field and its effect on C and P for each row.

`__________`

**1.4.** Если разрешать по одному совпадению F с целью, какие строки пройдут ошибочно? Сколько их и почему?

If matching the target F alone granted permission, which rows would pass incorrectly? How many and why?

`__________`

## 2. Что можно сравнивать? / What can be compared?

Примените первое подходящее правило. / Apply the first matching rule.

| Класс / Class | Условие / Condition |
|---|---|
| UNKNOWN | Хотя бы один ярлык неизвестен. / At least one label is unknown. |
| CROSS | Оба известны, каталоги разные. / Both are known and the catalogues differ. |
| SAME | Один каталог, одинаковые ярлыки. / Same catalogue and identical labels. |
| DIFFERENT | Один каталог, разные ярлыки. / Same catalogue and different labels. |

**2.1.** Определите класс каждой пары. / Classify each pair.

| № | Первый / First | Второй / Second | Класс / Class |
|---|---|---|---|
| 1 | `W:iris` | `W:iris` | `________` |
| 2 | `W:mint` | `W:iris` | `________` |
| 3 | `W:iris` | `F:iris` | `________` |
| 4 | `F:mint` | `W:mint` | `________` |
| 5 | `F:iris` | `F:mint` | `________` |
| 6 | `F:iris` | `F:iris` | `________` |
| 7 | `?` | `F:iris` | `________` |

**2.2.** Найдите в части 1 пару с одинаковым W и разными F, затем наоборот. Объясните оба примера.

Find a pair in Part 1 with equal W and different F, then the reverse. Explain both examples.

`__________`

**2.3.** Для `M r2 4,1,4 T` запишите точный текст, W и F. Объясните обработку повторяющегося номера.

For `M r2 4,1,4 T`, record the exact text, W and F. Explain how to handle the repeated number.

Текст / Text `__________` · W `______` · F `______`

**2.4.** Для M r2 соедините строки 4,1 до обрезки краёв общего текста. Сравните с T. Почему T сохраняет двойной пробел в 2,3?

For M r2, join lines 4,1 before trimming the combined text. Compare with T. Why does T preserve the double space in 2,3?

`__________`

## 3. Проверяем свидетельства / Checking evidence

База содержит разрешённую запись, верный текст, W и F и журнал, который связывает источник, способ извлечения и результат. Каждая строка меняет одно условие базы независимо. Для Z и poster журнал отражает изменение.

The base has the permitted record, correct text, W and F, and a log linking source, extraction method and result. Each row independently changes one condition. For Z and poster the log reflects that change.

P проверяет пять записанных полей. Если редакция пропущена, не восстанавливайте её по W. Для неизвестного P пишите `?`. Выберите первое подходящее решение.

P checks the five recorded fields. If the edition is missing, do not infer it from W. Mark an unknown P with `?`. Choose the first applicable decision.

| Решение / Decision | Условие / Condition |
|---|---|
| CHECK | Известное свидетельство противоречит другим данным. / Known evidence contradicts other information. |
| OUT | Известные поля исключают совпадение с разрешением. / Known fields rule out a permission match. |
| WAIT | Не хватает требуемого поля или документальной связи. / A required field or documented link is missing. |
| OK | Все поля разрешены, свидетельства полны и согласованы. / All fields are permitted and the evidence is complete and consistent. |

Только OK разрешает использование в игре. / Only OK allows use in the game.

**3.1.** Заполните P для каждой проверки. / Complete P for each check.

**3.2.** Запишите решение и краткую причину. Назовите все допустимые случаи.

Record the decision and a brief reason. List every permitted case.

| № | Условие / Condition | P | Решение / Decision | Причина / Reason |
|---|---|---|---|---|
| 1 | Подтверждённая база / Verified base | `_` | `__` | `________` |
| 2 | Имя Z / Name Z | `_` | `__` | `________` |
| 3 | Назначение poster / Purpose poster | `_` | `__` | `________` |
| 4 | Редакция `?` / Edition `?` | `_` | `__` | `________` |
| 5 | Текст совпал, связь F с рецептом отсутствует. / Text matches, documented link from F to the recipe is missing. | `_` | `__` | `________` |
| 6 | В квитанции / Receipt shows `W:mint` | `_` | `__` | `________` |
| 7 | В квитанции / Receipt shows `F:mint` | `_` | `__` | `________` |

**3.3.** Сравните 5 и 7. Чем отсутствие доказательства отличается от противоречия? Что нужно проверить?

Compare 5 and 7. How does missing evidence differ from a contradiction? What needs checking?

`__________`

**3.4.** Доказывает ли совпадение текста происхождение и разрешение? Гарантирует ли P = 1 решение OK? Приведите примеры.

Does equal text prove origin and permission? Does P = 1 guarantee OK? Give examples.

`__________`

**Конец ученического листа / End of learner worksheet**
