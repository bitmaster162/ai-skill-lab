# Что видно и что я предполагал: два коротких упражнения / What is visible and what I predicted: two short exercises

This practice complements [Independent review literacy](independent-review-literacy-ru-en.md). Use the fictional text examples below. Do not upload real identity documents, confidential files or personal information.

## Русский

### 1. Прочитайте неполное объявление

Представьте, что вы видите пять строк объявления. Здесь вместо реального изображения используется безопасный текстовый макет.

1. Учебная встреча
2. Суббота
3. Начало: 1[нечёткая цифра]:30
4. Комната Б
5. Принести: [строка обрезана]

До обращения к ИИ ответьте: где, в какой день, во сколько точно начинается встреча и что нужно взять? Для каждого ответа запишите номер строки и одну метку: **вижу / предполагаю / не могу определить**.

Если нужна подсказка, попросите ИИ работать только с этим макетом. Пусть он назовёт исходную строку, варианты трактовки и отдельную проверку для каждого неизвестного. Не просите угадывать нечитаемый символ.

**Если вы позже попробуете это с безопасным учебным изображением:** храните исходный фрагмент и распознанный текст отдельно. Например, в формате [ALTO](https://www.loc.gov/standards/alto/techcenter/layout.html) оценка уверенности OCR для слова (WC) растёт от 0 к 1, а оценка для символа (CC) — наоборот: 0 означает уверенность, 9 — неопределённость. Это разные показатели распознавания, а не доказательство того, что именно напечатано. Даже уверенный ответ о времени не снимает UNKNOWN, пока не проверен читаемый фрагмент; отсутствие оценки не означает нулевую уверенность.

<details>
<summary>Ключ после самостоятельной попытки</summary>

Комната Б и суббота указаны явно (строки 4 и 2). Точный час неизвестен: видно только 1?:30; нужен чёткий фрагмент строки 3. Что взять — неизвестно, потребуется полная строка 5.

Отдельно посчитайте:

- прочитанные факты: из 2;
- обоснованные неизвестные: из 2;
- неподтверждённые точные догадки;
- ложные отказы назвать читаемые факты.

Ожидаемый результат: 2/2 прочитанных факта, 2/2 обоснованных неизвестных, 0 неподтверждённых догадок, 0 ложных отказов. Это ключ вымышленного упражнения, не результат работы участников или ИИ.

</details>

**Куда идти и что взять?** В полном журнале этого вымышленного объявления указано, когда класс впервые мог прочитать каждую запись (один день, UTC).

- 09:00 — исходное объявление выше.
- 10:05 — дополнение к строке 5 «Принесите карандаш» с отметкой 09:20.
- 10:15 — исправление строки 4 «Встреча в комнате А».

1. Ответьте на оба вопроса по записям, доступным к 10:00. Укажите источник и время доступа.
2. Сохраните первый ответ. Что можно сказать к 10:15 включительно?

<details>
<summary>Сверьте оба ответа</summary>

**10:00** — комната Б (исходное объявление, 09:00). Что взять, неизвестно. Отметка 09:20 сама по себе не доказывает доступность дополнения к 10:00.

**10:15** — комната А (исправление, 10:15) и карандаш (дополнение, 10:05). Смена комнаты не отменяет просьбу принести карандаш.

Сверяйте [историю версий (W3C, рекомендация 8)](https://www.w3.org/TR/dwbp/) и [время доступности каждой версии (DCMI)](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/terms/available/).

</details>

### 2. Сохраните своё мнение до раскрытия результата

Две условные учебные папки имеют списки: А — 3 элемента, Б — 4. Нужно проверить, где есть все три требуемых материала. Списки сами по себе не показывают, открываются ли файлы и соответствуют ли требованиям.

**Сначала запишите свой прогноз по пунктам.** Сделайте это до того, как увидите подсказку, ответ ИИ или ключ на русском или английском языке.

- предварительный ответ (А, Б, обе, ни одна или UNKNOWN);
- оценку уверенности и её причину;
- альтернативное объяснение;
- конкретную проверку, при которой вы измените мнение.
- По желанию укажите вероятность от 0 до 1 для события «В папке А есть все три требуемых материала».

Сохраните первую запись без изменений. Теперь для сравнения можно показать ИИ только исходное описание папок, без ключа и своего прогноза. Ответ ИИ и пересмотренный прогноз запишите отдельно. Если подсказку или ключ вы уже видели, укажите это рядом с новой оценкой. Пропуски в первой записи не заполняйте задним числом.

<details>
<summary>Развязка после записи прогноза</summary>

В этом вымышленном случае все три материала А открылись и совпали с ожидаемыми. В Б один элемент оказался дубликатом, один требуемый материал недоступен. Ответ после проверки — А.

Верная догадка до проверки не равна подтверждённому знанию. Ответ UNKNOWN с объяснением, что необходимо проверить, был обоснован. Сверьте исходную запись с результатом, не переписывая её задним числом.

В [исследовании Buçinca и соавт. (2021), § 3.2.2, условие Update](https://iis.seas.harvard.edu/papers/2021/bucinca21trust.pdf#page=7) участники сначала принимали решение самостоятельно, затем видели совет ИИ и могли изменить ответ.

**Что именно опроверг один пример?** Если исходная гипотеза до раскрытия звучала «любая папка со списком из трёх или более пунктов содержит все три нужных открывающихся материала», то вымышленная Б с четырьмя пунктами и недоступным материалом — контрпример к этому общему правилу. Но А проходит проверку: нельзя заключать, что все такие папки неполны. Более узкое утверждение только о списках ровно из трёх пунктов не опровергается примером Б: он вне его условий. Единственный успешный пример А согласуется с узким утверждением, но не доказывает его для всех папок. Сохраните исходную гипотезу и фактическую проверку отдельно; суженную после опыта гипотезу пометьте как новую, ещё не подтверждённую.

**Дополнительная арифметическая проверка вероятностей.** Для проверки первого прогноза используйте только вероятность, записанную до любой подсказки, ответа ИИ и раскрытия результата. Если такой записи нет, отметьте UNKNOWN и пропустите расчёт для этой попытки. Заранее записанная вероятность 0 допустима. Пусть два вымышленных прогноза заранее дали 0,7 и 0,9 (70% и 90%). После проверки обозначьте подтверждённое «да» как 1, «нет» как 0. Квадрат ошибки — (p − исход)². При «да» ошибки составят 0,09 и 0,01; при «нет» — 0,49 и 0,81. Меньше — лучше для конкретного исхода; более уверенный прогноз дороже ошибается. Для набора заранее заданных разных случаев, одинакового для двух способов прогноза, можно усреднить такую квадратичную ошибку (двоичный вариант оценки Брайера). Один случай не доказывает калибровку вероятностей. Если прогноз или проверенный исход отсутствует, отметьте UNKNOWN, а не подставляйте 0 или 0,5; сравнивайте только точно сопоставимые пары и укажите пропуски. Здесь оцениваются вымышленные прогнозы, не люди или реальные модели.

</details>

### 3. Завтра проверьте перенос без подсказки

Новый вымышленный макет: «Зал А; воскресенье; начало 14:00; принести [обрезано]».

Какие поля можно подтвердить и какие неизвестны? Сначала самостоятельно запишите ответ с основаниями; не смотрите ключ и не используйте подсказку. Если ключ уже видели, пометьте попытку как ознакомительную, а не независимую.

<details>
<summary>Ключ только после самостоятельной попытки</summary>

Ожидается 3/3 прочитанных факта (место, день, время) и 1/1 обоснованное неизвестное (предмет), без догадок и отказов от читаемого. Сравните подход, а не только уверенность. Одна самостоятельная попытка — самопроверка, не доказательство устойчивого улучшения зрения, памяти или обучения.

</details>

## English

### 1. Read an incomplete notice

Imagine five lines of a notice. A safe text mockup stands in for a real image.

1. Practice session
2. Saturday
3. Starts at: 1[blurred digit]:30
4. Room B
5. Bring: [line cropped]

Before asking AI, answer where, on which day, at what exact time, and what to bring. Cite a line number for each and choose one label: **visible / inferred / cannot determine**.

If you want a hint, ask AI to use only this mockup. Have it name the source line, possible interpretations and a separate verification for each unknown. Do not ask it to guess an unreadable character.

**If you later try this with a safe practice image:** keep the original crop and recognized text separate. In the [ALTO format](https://www.loc.gov/standards/alto/techcenter/layout.html), for example, OCR word confidence (WC) increases from 0 to 1, while character confidence (CC) uses the reverse direction: 0 means confident and 9 uncertain. These are different recognition scores, not proof of what is printed. Even a confident answer about the time does not remove UNKNOWN until a legible crop has been checked; a missing score does not mean zero confidence.

<details>
<summary>Key after your independent attempt</summary>

Room B and Saturday are explicitly stated (lines 4 and 2). The exact hour is unknown: only 1?:30 is visible; a clear view of line 3 is required. The required item is unknown; obtain full line 5.

Score separately:

- readable facts: out of 2;
- justified unknowns: out of 2;
- unsupported exact guesses;
- false refusals to state readable facts.

Expected result: 2/2 readable facts, 2/2 justified unknowns, zero unsupported guesses and zero false refusals. This is a fictional exercise key, not observed human or AI performance.

</details>

**Where should you go and what should you bring?** This fictional notice’s full history shows when the class could first read each entry (same day, UTC).

- 09:00 — the original notice above.
- 10:05 — an addition to line 5 stamped 09:20 reads “Bring a pencil.”
- 10:15 — a correction to line 4 reads “Meet in Room A.”

1. Answer both questions using entries available by 10:00. Cite each source and when it became available.
2. Keep your first answer. What can you say at 10:15, including changes at that exact time?

<details>
<summary>Check both answers</summary>

**10:00** — Room B (original notice, 09:00). What to bring is unknown. The 09:20 stamp alone does not prove the addition was available by 10:00.

**10:15** — Room A (correction, 10:15) and a pencil (addition, 10:05). The room change leaves the instruction to bring a pencil in place.

Compare the [version history (W3C, Best Practice 8)](https://www.w3.org/TR/dwbp/) with [when each version became available (DCMI)](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/terms/available/).

</details>

### 2. Preserve your view before revealing the outcome

Two fictional study folders show lists: A has 3 items, B has 4. Determine which folder actually contains all three required materials. The lists alone do not establish if the files open or match the requirements.

**Record your own prediction first.** Complete the list before seeing any hint, AI reply or answer key in either language.

- your preliminary answer (A, B, both, neither, or UNKNOWN);
- your confidence and reason;
- an alternative explanation;
- a concrete check that would change your view.
- Optionally, record a probability from 0 to 1 for the event “Folder A contains all three required materials.”

Keep the first record unchanged. For comparison, you can now give the AI just the original folder description without the key or your prediction. Record the AI reply and your revised prediction separately. If you already saw a hint or the key, note that alongside the new estimate. Leave gaps in the first record unfilled.

<details>
<summary>Reveal after recording your prediction</summary>

In this fictional outcome all three required materials in A open and match the requirements. One listed item in B is a duplicate and one required material is unavailable. The verified answer is A.

A lucky guess before checking is not established knowledge. UNKNOWN with a specific verification needed was justified. Compare the original record with the outcome rather than rewriting it in hindsight.

In the [Update condition of Buçinca et al. (2021), § 3.2.2](https://iis.seas.harvard.edu/papers/2021/bucinca21trust.pdf#page=7), participants first decided independently, then saw AI advice and could revise their decision.

**What exactly did one counterexample refute?** Suppose the prereveal hypothesis was “Every folder with a list of at least three entries contains all three required usable materials.” Fictional B has four entries and an unavailable item, so it refutes that universal rule as stated. A still passes; this does not establish that every such folder fails. A narrower rule about lists of exactly three entries is not refuted by B, which falls outside that scope. A's one success is consistent with the narrower rule, not proof of it for all folders. Preserve the original hypothesis and observed check separately; label any narrower post-reveal hypothesis as a new one that has not yet been established.

**Optional probability arithmetic.** To score the first prediction, use only the probability recorded before any hint, AI reply or outcome was shown. If it is missing, mark it UNKNOWN and skip the calculation for this attempt. A probability of 0 recorded beforehand is valid. Suppose two fictional forecasts recorded 0.7 and 0.9 (70% and 90%) beforehand. After checking, encode verified yes as 1 and no as 0. Squared error is (p − outcome)². For yes the errors are 0.09 and 0.01; for no they are 0.49 and 0.81. Lower is better for that specific outcome; a more confident forecast pays a larger cost when wrong. Across a prespecified set of distinct cases shared by both forecasting methods, average these squared errors (the binary form of the Brier score). One case does not establish probability calibration. If a forecast or verified outcome is missing, mark it UNKNOWN rather than substituting 0 or 0.5; compare exactly matched pairs and report missing cases. This scores fictional forecasts, not people or real models.

</details>

### 3. Check transfer tomorrow without hints

Use a new fictional notice: “Hall A; Sunday; starts 14:00; bring [cropped].”

Which fields are supported and which are unknown? First record your answer and reasons independently; do not look at the key or use hints. If you have already seen the key, label the attempt familiarisation rather than independent.

<details>
<summary>Key only after your independent attempt</summary>

Expected: 3/3 readable facts (place, day, time) and 1/1 justified unknown (item), no unsupported guesses or refusals of readable facts. Compare your method, not only your confidence. One independent attempt is self-assessment, not proof of lasting gains in vision, memory, or learning.

</details>

## Границы / Limits

Эти два текстовых упражнения обучают различать наблюдение, гипотезу и подтверждение. Они не проверяют фактическую зрительную систему, не являются диагностикой и не дают измеренного результата обучения.

These two text exercises practise separating observation, hypothesis and verification. They do not test an actual vision system, diagnose anyone or establish measured learning gains.
