# Сколько времени остаётся у команды? / Team capacity worksheet

**RU.** Команда предполагает, что сможет высвободить 30% времени на повторяющейся задаче. Сколько останется после проверки черновиков, исправлений и настройки? Числа в примере вымышлены. Заполняйте свободный столбец только сводными данными.

**EN.** A team assumes it can free up 30% of the time it spends on a recurring task. How much time remains after reviewing drafts, correcting errors and setting up the process? The example is fictional. Use only aggregate figures in the blank column.

## Условия сравнения / Make the comparison fair

- **RU.** Выберите один процесс. Сравните один и тот же объём работы при одинаковых требованиях к качеству. Замерьте время проверки по первоисточнику и время исправлений отдельно. Учитывайте повторные проверки. Вычитайте только затраты времени, ещё не учтённые в исходной оценке.
- **EN.** Choose one workflow. Compare the same workload at the same quality standard. Time the source checks and corrections separately. Include repeat checks. Deduct only time that has not already been counted in the initial estimate.

| Условие / Condition | Пример / Example | Ваш процесс / Your workflow |
| --- | --- | --- |
| Задача / Task | Черновик ответа по заметке / Draft a reply from a note | ______ |
| Критерий качества / Quality standard | Каждое утверждение сверено с заметкой / Every claim checked against the note | ______ |
| Период / Period | Средний месяц / Average month | ______ |

## Рабочий лист / Worksheet

**RU.** Чтобы оценить среднюю месячную нагрузку, умножьте число участников на часы рутины на человека в неделю и на 52/12. Умножьте результат на предполагаемую долю высвобождения. Для перевода минут в часы разделите их на 60.

**EN.** To estimate the average monthly workload, multiply the number of people by weekly routine hours per person and by 52/12. Multiply the result by the assumed share of time freed. Divide minutes by 60 to convert them to hours.

| Показатель / Measure | Пример / Example | Ваш процесс / Your workflow |
| --- | ---: | --- |
| Число участников / People in the workflow | 3 | ______ |
| Часов рутины на человека в неделю / Weekly routine hours per person | 10 | ______ |
| Предполагаемая доля высвобождения / Assumed share of time freed | 30% | ______ |
| Часов рутины в среднем за месяц / Average monthly routine hours | 130 | ______ |
| Потенциал до дополнительных затрат времени / Gross potential hours | **39** | ______ |
| Проверок в месяц на всю команду / Monthly reviews across the team | 468 | ______ |
| Минут на одну проверку в среднем / Average minutes per review | 5 | ______ |
| Часов на проверку за месяц / Monthly review hours | 39 | ______ |
| Часов на исправления за месяц / Monthly rework hours | 1 | ______ |
| Часов на разовую настройку в первом месяце / One-off setup hours in the first month | 2 | ______ |
| Баланс часов в обычный месяц / Recurring monthly balance in hours | **−1** | ______ |
| Баланс часов в первый месяц / First-month balance in hours | **−3** | ______ |

## Разбор / Worked example

| Шаг / Step | Расчёт в часах / Calculation in hours |
| --- | ---: |
| Рутина / Routine | 3 × 10 × 52 / 12 = 130 |
| Валовой потенциал / Gross potential | 130 × 30% = 39 |
| Проверка / Review | 468 × 5 / 60 = 39 |
| Обычный месяц / Recurring month | 39 − 39 − 1 = −1 |
| Первый месяц / First month | −1 − 2 = −3 |

**RU.** 39 часов — расчётный потенциал при выбранной доле 30%. Уже 468 проверок по 5 минут занимают все 39 часов. На том же объёме работы команде нужен 1 дополнительный час в обычный месяц и 3 дополнительных часа в первый месяц с учётом настройки. Реальный результат можно установить только по замерам.

**EN.** The 39 hours are a scenario estimate based on the assumed 30% share. Just 468 reviews at 5 minutes each consume all 39 hours. For the same workload, the team needs 1 extra hour in a recurring month and 3 extra hours in the first month including setup. Only measurements can establish the actual outcome.

## Как читать результат калькулятора / Reading the calculator output

### 1. Стоимость времени / Value of time

**RU.** В [калькуляторе](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BusinessValueCalculator.tsx#L53-L79) по умолчанию заданы 3 участника, 10 часов рутины в неделю на человека, доля высвобождения 30% и условная стоимость часа 25 долларов США. Калькулятор показывает валовой потенциал в 39 часов, или 39 × 25 = 975 долларов. В рабочем листе мы дополнительно оцениваем проверку, исправления и настройку по той же ставке. Для своего процесса укажите стоимость часа по каждому виду работы.

**EN.** The [calculator](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BusinessValueCalculator.tsx#L53-L79) defaults to 3 people, 10 hours of routine work per person per week, an assumed 30% reduction in routine work and an estimated USD 25 per hour. It reports 39 gross hours worth 39 × 25 = USD 975. The worksheet also values review, rework and setup at the same illustrative USD 25 per hour. For your own workflow, enter the hourly value for each activity.

**RU.** Валюта ______. Час основной работы ______. Час проверки ______. Час исправлений ______. Час настройки ______.

**EN.** Currency ______. Hourly value of routine work ______, review ______, rework ______, setup ______.

| Статья / Item | Расчёт / Calculation | Часы / Hours | Оценка времени / Time value (USD) | Ваши данные / Your figures |
|---|---|---:|---:|---|
| Базовая нагрузка, справочно / Baseline for reference | 3 × 10 × 52 / 12 | 130 | 3,250 | ______ |
| Валовой потенциал / Gross potential | 130 × 30% | +39 | +975 | ______ |
| Проверки по первоисточнику / Source checks | −468 × 5 / 60 | −39 | −975 | ______ |
| Исправления / Rework | −60 / 60 | −1 | −25 | ______ |
| **Обычный месяц / Recurring month** | **39 − 39 − 1** | **−1** | **−25** | ______ |
| Разовая настройка / One-off setup | −120 / 60 | −2 | −50 | ______ |
| **Первый месяц / First month** | **−1 − 2** | **−3** | **−75** | ______ |

**RU.** Положительный знак означает потенциально свободное время. Минус показывает дополнительную нагрузку. Основная работа занимает 130 − 39 = 91 час. С проверкой и исправлениями получается 91 + 39 + 1 = 131 час, с настройкой — 133. Проверки и исправления в сумме стоят 975 + 25 = 1 000 долларов в обычный месяц. С учётом настройки в первый месяц получается 1 000 + 50 = 1 050 долларов. Это условная оценка труда. Фактическое изменение расходов неизвестно.

**EN.** A positive sign means potentially available time. A negative sign means additional work. Routine work takes 130 − 39 = 91 hours. Review and rework bring the total to 91 + 39 + 1 = 131 hours, plus setup for a first-month total of 133. Review and rework together are valued at 975 + 25 = USD 1,000 in a recurring month. Setup brings the first-month cost to 1,000 + 50 = USD 1,050. These are illustrative labour values. Actual spending changes are unknown.

**RU.** Для своих ставок умножьте часы каждого вида работы на его ставку. Из стоимости высвобождаемого времени вычтите стоимость проверок и исправлений. Разовую настройку вычтите только в первый месяц. Если ставки различаются, нулевой баланс часов может давать ненулевую разницу в стоимости труда.

**EN.** With your own rates, multiply each activity's hours by its hourly value. Deduct review and rework from the value of the time freed. Deduct setup only in the first month. When rates differ, breaking even in hours can still leave a difference in labour value.

### 2. Когда затраты времени равны выигрышу? / When do the hours break even?

| Условие / Condition | Обычный месяц / Recurring month | Первый месяц / First month |
|---|---:|---:|
| Минут на все проверки / Minutes available for all reviews | 2,340 − 60 = 2,280 | 2,340 − 60 − 120 = 2,160 |
| При 468 проверках, минут на одну / Minutes each at 468 reviews | 2,280 / 468 ≈ 4.8718 | 2,160 / 468 ≈ 4.6154 |
| При 5 минутах, проверок всего / Reviews at 5 minutes each | 456 | 432 |

**RU.** Равенство даёт нулевой баланс. Чтобы высвободить время, нужна меньшая суммарная длительность при том же качестве. Сравнивайте до округления. При 468 обязательных проверках нельзя просто пропустить часть из них ради положительного результата.

**EN.** Equality leaves zero time available. A positive balance needs less total review time at the same quality. Compare before rounding. If all 468 reviews are required, skipping some would invalidate the comparison.

### 3. Какие платежи изменились? / What changed in cash terms?

**RU.** Выберите один период, валюту и сопоставимый объём принятых работ. Используйте только сводные значения. Для каждой суммы укажите источник и дату. Учитывайте только изменение по сравнению с исходным процессом. Если одни и те же часы уже включены в счёт подрядчика, не вычитайте их стоимость ещё раз.

**EN.** Choose one period, one currency and comparable volumes of accepted work. Use aggregate figures only. Record a source and date for each amount. Count only changes relative to the original workflow. If a contractor invoice already covers particular hours, do not deduct those hours a second time.

**Период / Period** ______ · **Валюта / Currency** ______ · **Объём принятых работ до и после / Accepted units before and after** ______ / ______ · **Критерий качества / Quality standard** ______

| Фактические изменения за период / Actual changes over the period | Пример / Example | Сумма / Amount | Основание и дата / Source and date |
|---|---|---|---|
| B1 · Подтверждённое сокращение выплат за прежнюю работу / Verified reduction in payments for the original work | ? | ______ | ______ |
| B2 · Дополнительные поступления за вычетом связанных переменных затрат / Incremental receipts less associated variable costs | ? | ______ | ______ |
| C1 · Разовые платежи за внедрение, интеграцию и обучение / One-off implementation, integration and training payments | ? | ______ | ______ |
| C2 · Дополнительные платежи за модели, API, лицензии и инфраструктуру / Incremental model, API, licence and infrastructure payments | ? | ______ | ______ |
| C3 · Доплаты за проверку, исправления, поддержку и последствия ошибок / Additional payments for review, rework, support and error consequences | ? | ______ | ______ |
| C4 · Прочие дополнительные издержки, включая применимые налоги и комиссии / Other incremental costs including applicable taxes and fees | ? | ______ | ______ |

**RU.** Для простой денежной оценки за выбранный период определите B = B1 + B2 и C = C1 + C2 + C3 + C4. Каждую выгоду и затрату учитывайте один раз. Затраты, уже вычтенные из поступлений в B2, исключите из C. Освободившийся час при неизменной зарплате сам по себе не уменьшает выплаты в B1. Денежный баланс равен B − C. Если обе суммы подтверждены полностью и C > 0, отдача на дополнительные расходы за период в процентах равна 100 × (B − C) / C. При неизвестном B или C результат остаётся неизвестным. При C = 0 отношение не определено. В учебном примере денежный баланс и ROI неизвестны.

**EN.** For a simple cash comparison over the selected period, use B = B1 + B2 and C = C1 + C2 + C3 + C4. Count each benefit and cost once. Exclude costs already deducted in B2 from C. Freeing an hour at unchanged pay does not by itself reduce payments in B1. The cash balance is B − C. When both totals are fully verified and C > 0, the percentage return on incremental spend for the period is 100 × (B − C) / C. Unknown B or C leaves the return unknown. At C = 0 the ratio is undefined. Both cash balance and ROI are unknown in this example.

**B** ______ · **C** ______ · **Денежный баланс / Cash balance** ______ · **Отдача за период / Period return (%)** ______

**RU.** Укажите «?» для неизвестных значений. Ноль требует подтверждения. / **EN.** Enter “?” for an unknown amount. A zero needs evidence.

### 4. Три проверки против ошибочного вывода / Three checks against a misleading claim

| Ошибочный вывод / Misleading claim | Проверка на тех же данных / Check using the same inputs |
|---|---|
| 1. «Можно сэкономить 975 долларов в месяц». / “We can save USD 975 a month.” | **RU.** 468 проверок уже относятся ко всей команде. Они занимают 39 часов, или все 975 долларов потенциальной стоимости времени. Исправления добавляют ещё час. **EN.** The 468 reviews already cover the whole team. They use 39 hours, consuming the entire USD 975 of potential time value. Rework adds another hour. |
| 2. «Каждый месяц теряем по 3 часа». / “We lose three hours every month.” | **RU.** Настройка разовая. При неизменных условиях за 12 месяцев баланс составил бы −3 + 11 × (−1) = −14 часов, или −350 долларов условной стоимости времени. **EN.** Setup occurs once. With unchanged assumptions, twelve months would total −3 + 11 × (−1) = −14 hours, equivalent to 14 extra hours valued at USD 350. |
| 3. «ROI равен −25 / 975 ≈ −2,56%». / “ROI is −25 / 975 ≈ −2.56%.” | **RU.** В знаменателе стоит валовая стоимость времени, а в числителе — оценка лишнего часа со знаком минус. Фактические расходы и денежный результат неизвестны. **EN.** The denominator is the gross value of time. The numerator values an extra hour of work as a negative balance. Actual investment and cash impact are unknown. |

### 5. Текст для обсуждения / Brief for a review meeting

> **RU.** Это расчётный сценарий. Команде нужно проверить исходные предположения. Прогноза или гарантии экономии нет. При текущих допущениях из 130 часов в месяц потенциально высвобождаются 39 часов стоимостью 975 долларов США до дополнительных затрат. После проверки и исправлений требуется один дополнительный час в обычный месяц и три в первый с учётом настройки. Денежная экономия и доходность вложений не установлены.

> **EN.** This is a planning scenario. The team needs to validate the workflow assumptions. No savings are forecast or guaranteed. Of 130 monthly hours, 39 could be freed at a gross time value of USD 975 before additional costs. Review and rework leave one extra hour of work in a recurring month and three in the first month including setup. Cash savings and return on investment remain unverified.

**RU.** Решение по примеру — проверить фактическое время и качество на сопоставимых задачах до расширения процесса. Данные для следующего обсуждения — объём принятых работ, число и длительность всех проверок, включая повторные, минуты исправлений и настройки, подтверждённые изменения платежей.

**EN.** For this example, measure actual time and quality on comparable work before expanding the workflow. Bring accepted work volume, review counts and durations including repeat checks, rework and setup minutes, and verified payment changes to the next discussion.

## Самопроверка и ключ / Practice cases and answer key

**RU.** Во всех 20 примерах валовой потенциал равен 2 340 минутам. Закройте два правых столбца и посчитайте баланс в минутах. Из 2 340 вычтите общее время проверки (число проверок × минуты на проверку) и время исправлений. Только в первом месяце дополнительно вычтите время настройки.

**EN.** All 20 cases start with 2,340 gross potential minutes. Cover the two rightmost columns and calculate the balances in minutes. From 2,340 subtract total review time (number of reviews × minutes per review) and rework time. Deduct one-off setup in the first month only.

**? = UNKNOWN.** Если исходное значение неизвестно, оставьте зависимый результат неизвестным. Ноль ставьте только при подтверждённом отсутствии затрат. Отрицательный баланс показывает, сколько дополнительного времени потребуется. / If an input is unknown, leave any result that depends on it unknown. Use zero only for a known absence of extra work. A negative balance shows how much extra time is needed.

| № | Проверок / Reviews | Мин на проверку / Min per review | Исправления / Rework (min) | Настройка / Setup (min) | Обычный / Recurring (min) | Первый / First (min) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 468 | 2 | 0 | 0 | 1404 | 1404 |
| 2 | 468 | 3 | 0 | 0 | 936 | 936 |
| 3 | 468 | 4 | 0 | 0 | 468 | 468 |
| 4 | 468 | 5 | 0 | 0 | 0 | 0 |
| 5 | 432 | 5 | 0 | 0 | 180 | 180 |
| 6 | 456 | 5 | 0 | 0 | 60 | 60 |
| 7 | 467 | 5 | 0 | 0 | 5 | 5 |
| 8 | 469 | 5 | 0 | 0 | −5 | −5 |
| 9 | 456 | 5 | 15 | 30 | 45 | 15 |
| 10 | 456 | 5 | 30 | 30 | 30 | 0 |
| 11 | 456 | 5 | 60 | 30 | 0 | −30 |
| 12 | 456 | 5 | 90 | 30 | −30 | −60 |
| 13 | 468 | 5 | 60 | 0 | −60 | −60 |
| 14 | 468 | 5 | 60 | 30 | −60 | −90 |
| 15 | 468 | 5 | 60 | 60 | −60 | −120 |
| 16 | 468 | 5 | 60 | 120 | −60 | −180 |
| 17 | ? | 5 | 60 | 120 | ? | ? |
| 18 | 468 | ? | 60 | 120 | ? | ? |
| 19 | 468 | 5 | ? | 120 | ? | ? |
| 20 | 468 | 5 | 60 | ? | −60 | ? |

**RU.** В примере 20 разовая настройка неизвестна. Баланс обычного месяца всё равно можно определить. Если проверки и исправления занимают больше времени, чем удаётся высвободить, изучите причины перед расширением процесса.

**EN.** In case 20 the one-off setup time is unknown. You can still calculate the recurring balance. If checks and corrections take longer than the work they replace, investigate why before expanding the workflow.

[Как выбрать задачу для пилота](../../guides/aiskillab/ai-pilot-for-small-business.ru.md#L30-L40) · [Choosing a pilot task](../../guides/aiskillab/ai-pilot-for-small-business.en.md#L30-L40)
