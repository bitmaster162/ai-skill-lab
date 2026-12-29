# Поиск без ложного PASS / Search without false passes

## RU — практикум на 4–5 минут

**Для кого:** учащиеся, которые используют ИИ для поиска информации, проверки документов и подготовки ответов со ссылками.

**Цель:** различать корректность перехода, актуальность поисковой выдачи и идентичность источника.

Все примеры вымышлены. Для выполнения не нужны компьютер, доступ к реальному сайту или установка программ.

### 1. Три правила (30 секунд)

1. Успешный клик мышью не доказывает работу клавиатурного управления.
2. Пустая новая выдача не должна оставлять доступными результаты старого запроса.
3. После перестроения индекса номер строки может измениться. Цитату проверяют по документу, редакции, месту и содержимому фрагмента.

Используйте три оценки: **PASS** — свойство подтверждено; **FAIL** — наблюдается конкретное нарушение; **HOLD** — доказательств недостаточно.

### 2. Упражнение №1. Поиск и клавиатура (90 секунд)

Представьте поиск по базе бытовых инструкций.

| Шаг | Действие | Наблюдение |
|---|---|---|
| 1 | Ввести «кофемашина» | Найдены «Очистка фильтра» и «Замена воды». |
| 2 | Нажать мышью на «Замена воды» | Открылась нужная инструкция. |
| 3 | Вернуться к поиску, выделить «Очистка фильтра» клавиатурой и нажать Enter | Открылась «Замена воды». |
| 4 | Ввести «ремонт космического корабля» | Отображается «Ничего не найдено», но старый переход сохранился. |
| 5 | Нажать Enter | Открылась «Замена воды» из прежнего запроса. |

**Задание:** отдельно оцените переход мышью, выбор клавиатурой и обработку пустой выдачи. Назовите наблюдение, подтверждающее каждую оценку.

### 3. Упражнение №2. Цитата после перестроения индекса (90 секунд)

В ответе ИИ использованы две цитаты. После обновления поиска изменились внутренние номера строк.

| Цитата | До обновления | После обновления |
|---|---|---|
| A | Строка 17; документ K17; редакция 2; раздел 3: «Промойте фильтр водой». | Строка 42; документ K17; редакция 2; раздел 3: «Промойте фильтр водой». |
| B | Строка 25; документ R21; редакция 1; раздел 2: «Возврат в течение 14 дней». | Строка 25; документ R99; редакция 1; раздел 2: «Возврат в течение 30 дней». |

**Задание:** оцените, можно ли подтвердить каждую исходную цитату через новую поисковую выдачу. Объясните роль номера строки. Оба текста вымышлены; не судите по ним о действующих правилах возврата.

**Дополнительный вопрос:** для цитаты B сохранилась только старая поисковая запись; оригинал R21 редакции 1 недоступен. Оцените отдельно текущий переход и возможность подтвердить историческую цитату о 14 днях.

### 4. Ответы и самопроверка (60 секунд)

- **Упражнение 1:** мышь — PASS (шаг 2); клавиатура — FAIL (шаг 3); пустая выдача — FAIL (шаг 5). При отсутствии совпадений старый переход должен стать недоступным.
- **Упражнение 2:** A — PASS для проверенного фрагмента: документ, редакция, раздел и текст совпадают. B — FAIL для текущего перехода: номер строки сохранился, но документ и текст различаются.
- Дополнительный вопрос — текущий переход FAIL (открывается R99); историческая цитата HOLD (оригинал R21 недоступен). Ответы FAIL/FAIL и HOLD/HOLD неверны: это разные проверки.

**Чек-лист:** отдельно оценены мышь, клавиатура и пустая выдача (3/3); обе ссылки после перестроения и историческая цитата при отсутствии оригинала (3/3); названы четыре компонента проверки цитаты; объяснено, когда необходим HOLD.

**Граница:** успешное выполнение подтверждает понимание этих учебных ситуаций, а не исправность реального сайта или индекса.

---

## EN — 4–5 minute practice

**Audience:** learners who use AI to find information, check documents, and prepare answers with citations.

**Goal:** distinguish correct navigation, fresh search results, and source identity.

All examples are fictional. No computer, live website access, or software installation is required.

### 1. Three rules (30 seconds)

1. A successful mouse click does not prove keyboard navigation works.
2. A new search with no matches must not leave previous results active.
3. An index rebuild may change row numbers. Verify citations using the document, revision, passage location, and content.

Use three outcomes: **PASS** means the property is confirmed; **FAIL** means a specific violation is observed; **HOLD** means the available evidence is insufficient.

### 2. Exercise 1. Search and keyboard navigation (90 seconds)

Imagine a searchable collection of household appliance guides.

| Step | Action | Observation |
|---|---|---|
| 1 | Search for “coffee machine.” | “Cleaning the filter” and “Replacing the water” appear. |
| 2 | Click “Replacing the water.” | The correct guide opens. |
| 3 | Return to search, select “Cleaning the filter” using the keyboard, and press Enter. | “Replacing the water” opens instead. |
| 4 | Search for “spaceship repair.” | “No results found” appears, but the old navigation target remains active. |
| 5 | Press Enter. | “Replacing the water” opens from the previous query. |

**Task:** assess mouse navigation, keyboard navigation, and no-results handling separately. Identify the observation supporting each outcome.

### 3. Exercise 2. Citations after an index rebuild (90 seconds)

An AI answer contains two citations. The search index is rebuilt, changing its internal row numbers.

| Citation | Before the rebuild | After the rebuild |
|---|---|---|
| A | Row 17; document K17; revision 2; section 3: “Rinse the filter with water.” | Row 42; document K17; revision 2; section 3: “Rinse the filter with water.” |
| B | Row 25; document R21; revision 1; section 2: “Returns within 14 days.” | Row 25; document R99; revision 1; section 2: “Returns within 30 days.” |

**Task:** determine whether each original citation can be verified through the new search results. Explain the role of the row number. Both passages are fictional; do not infer any actual returns policy.

**Additional question:** for citation B, only the previous search record remains. The original R21 revision 1 is unavailable. Assess the current navigation target and the verifiability of the historical 14-day quotation separately.

### 4. Answers and self-check (60 seconds)

- **Exercise 1:** mouse — PASS (step 2); keyboard — FAIL (step 3); no-results handling — FAIL (step 5). When no matches remain, previous navigation targets must be inactive.
- **Exercise 2:** A — PASS for the inspected passage: the document, revision, section and text match. B — FAIL for the current navigation target: the row number is unchanged, but the document and text differ.
- Additional question — current navigation FAIL (R99 opens); historical quotation HOLD (the R21 original is unavailable). FAIL/FAIL and HOLD/HOLD are incorrect: these are different checks.

**Acceptance checklist:** separately assessed mouse, keyboard and no-results handling (3/3); both citations after the rebuild and the historical quotation when the original is unavailable (3/3); named four citation verification elements; explained when HOLD is necessary.

**Scope:** completing the exercise demonstrates understanding of these fictional scenarios. It does not validate a real website or search index.
