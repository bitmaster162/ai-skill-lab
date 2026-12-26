# Проверяй результат, а не уверенность ИИ / Check the result, not the AI's confidence

## Русский

**Цель.** За 10–15 минут научиться различать ответ, доказательство и собственное понимание. Это учебное упражнение, а не обещание, что ИИ или человек после него станет точнее.

### 1. Сначала решите сами

Возьмите простой пример. Сравните два вымышленных учебных набора: набор A содержит 6 карточек за 120 условных единиц, набор B — 9 за 180. В одном из описаний есть слово «проверено», но не указано, что именно проверяли.

До подсказки ответьте на два вопроса: в каком наборе одна карточка обходится дешевле (A, B или одинаково)? Доказывает ли слово «проверено», что качество лучше? Запишите ответы, причины и насколько вы уверены в каждом ответе. Сохраните первую запись без изменений, даже после подсказки или проверки. Не отправляйте личные сведения или настоящие договоры в учебный чат.

### 2. Проверьте не впечатление, а основание

Попросите ИИ: «Посчитай цену одной карточки в каждом наборе. Покажи, что известно из описания, какой вывод можно сделать и чего мы пока не знаем. Не придумывай недостающие сведения». Не воспринимайте авторитетную формулировку или красивое оформление как подтверждение. Если сравниваете два ответа, по возможности сначала прочитайте их без имени автора или названия ИИ, если это не важно для задачи. **Не убирайте** дату, цену, условия или исключения: они могут менять смысл.

**Три публикации — не обязательно три свидетельства.** В вымышленном упражнении три канала сообщают об одном событии: первый ссылается на исходное наблюдение S, второй пересказывает S своими словами, третий переводит S. Сколько независимых первичных наблюдений здесь подтверждено? Одно, хотя сообщений три. Не требуйте буквального совпадения текста и не называйте повторение фейком. Если у третьего сообщения источник неизвестен, отметьте отдельную неизвестную связь, а не автоматически независимый источник. Если другой наблюдатель действительно независимо зафиксировал событие, это второе первичное свидетельство после проверки его происхождения. [W3C PROV-DM, §2.1.2](https://www.w3.org/TR/prov-dm/#section-entity-activity-derivation) описывает связь производного материала с исходным. Сначала сохраните пути происхождения, затем считайте подтверждённые исходные наблюдения; не судите о достоверности по количеству площадок. Это упражнение, не оценка реальной новости.

### 3. Запишите четыре вещи

- **Ответ:** что вы выбрали?
- **Обоснование:** какое конкретное условие или факт поддерживает выбор?
- **Уверенность:** оцените её от 0 до 100.
- **Что изменило бы решение?** Назовите один новый факт, который действительно имеет значение.

<details>
<summary>Сверка после самостоятельной попытки</summary>

Оба набора стоят 20 условных единиц за карточку. По цене одной карточки они равны. Качество неизвестно, поскольку нет сведений о предмете и результате проверки. Сначала сохраните свой исходный ответ, затем отметьте, исправился ли он и использовали ли вы подсказку.

</details>

Если есть только заявление «проверено», запишите «неизвестно, что и кем проверено»; это не ошибка: сведений недостаточно для вывода. Если факты противоречат друг другу, не сглаживайте противоречие.

**Ещё одна проверка: правильный итог с неверными шагами.** Было 8 вымышленных карточек, добавили 5, затем убрали 5. В черновике написано: `8 + 5 = 12`; `12 − 5 = 8`. Проверьте отдельно итог и каждое показанное равенство, не глядя на сверку.

<details>
<summary>Сверка</summary>

Итог 8 верен, но оба показанных равенства ошибочны: `8 + 5 = 13`, а `12 − 5 = 7`. Правильный итог не подтверждает обоснование; если промежуточное вычисление не показано, оно остаётся непроверенным.

</details>

**Проверьте общий итог после округления.** Вымышленный учебный набор из 0,03 условной единицы нужно разделить на четыре равные доли. Точная доля 0,0075; если каждую отдельно округлить до сотых по правилу half-up, получим четыре раза по 0,01 и сумму 0,04 вместо 0,03. Значит, верное вычисление отдельной строки ещё не гарантирует верного итога. При заранее согласованном правиле «не распределять больше остатка» один учебный вариант даёт 0,01 + 0,01 + 0,01 + 0,00 = 0,03; он сохраняет итог, но не равенство долей. Если равенство обязательно, уточните допустимую точность или правило распределения, не скрывайте остаток. Проверяйте единицу, точность, правило округления, неотрицательный остаток и итог; отрицательные и нечисловые/бесконечные входы не допускаются в этой задаче. [Python Decimal](https://docs.python.org/3/library/decimal.html) различает точную десятичную арифметику, режимы округления и особые значения. Это учебная проверка, не алгоритм распоряжения деньгами.

### 4. Проверьте себя на следующий день без ИИ

Решите новую похожую вымышленную задачу без помощи ИИ. Набор A содержит 8 карточек за 96 условных единиц, набор B — 5 за 65. Какой набор дешевле за одну карточку? У B написано «качество проверено», но не указано, что проверяли и каков результат. Доказывает ли это лучшее качество? Снова запишите ответ, обоснование и уверенность. Сравнивайте не только скорость, но и точность фактов, наличие обоснования и способность признать отсутствие данных. Отдельно записывайте, пользовались ли вы подсказкой. Не открывайте ключ до первой записи. Если вы уже видели ответ или получили подсказку, отметьте попытку как ознакомительную, а не независимую.

В каждой попытке заполните две строки, по одной на вопрос. До сверки запишите ответ, обоснование и уверенность в ответе. Оставьте первую запись без изменений. После сверки отметьте результат (1 — верно, 0 — неверно, прочерк — проверить нельзя) и отдельно оцените обоснование по шкале 0–2 ниже.

| Попытка | Вопрос | Ответ | Обоснование | Уверенность 0–100% | Подсказка? | Результат | Балл за обоснование 0–2 |
|---|---|---|---|---|---|---|---|
| Сегодня, самостоятельно | Где карточка дешевле? | | | | Нет | | |
| Сегодня, самостоятельно | Доказано ли лучшее качество? | | | | Нет | | |
| Сегодня, после подсказки | Где карточка дешевле? | | | | Да / нет | | |
| Сегодня, после подсказки | Доказано ли лучшее качество? | | | | Да / нет | | |
| Завтра, новая задача | Где карточка дешевле? | | | | Нет / да (ключ уже видели или была подсказка) | | |
| Завтра, новая задача | Доказано ли лучшее качество? | | | | Нет / да (ключ уже видели или была подсказка) | | |

<details>
<summary>Завтрашняя сверка: откройте только после самостоятельной записи</summary>

A: 96 ÷ 8 = 12; B: 65 ÷ 5 = 13. Значит, A дешевле за одну карточку. Слово «качество проверено» не доказывает лучшего качества без сведений о предмете и результате проверки. Сохраните первую запись; отдельно отметьте совпадение каждого из двух ответов со сверкой и любые исправления.

</details>

Оцените правильность каждого ответа отдельно от качества обоснования. Для обоснования: 0 — нет ответа; 1 — ответ есть, но основания нет; 2 — ответ связан с конкретными проверяемыми условиями. Даже ответ с обоснованием может быть ошибочным. Отметьте отдельно факт, который требует проверки. Эта простая шкала нужна для практики; её точность как научного теста не проверена. Одна новая задача не доказывает устойчивый навык.

Если хотите отдельно тренировать точность уверенности, заранее определите её как вероятность, что именно выбранный ответ окажется правильным. После сверки переведите 0–100 в число p от 0 до 1, а проверенный исход — в y=1 для верного ответа или y=0 для неверного. Простой двоичный показатель Брайера — среднее (p − y)² по проверяемым независимым попыткам; меньше — лучше. При уверенности 80% вклад верного ответа равен 0,04, неверного — 0,64. Не оценивайте непроверяемые ответы как ошибочные; покажите число исключённых и не смешивайте ответы до подсказки с ответами после неё. Для проверки калибровки на серии новых вопросов сравните частоту правильных ответов с заранее указанной уверенностью (например, из десяти ответов с 80% верны восемь). Два примера не позволяют заключить, что уверенность откалибрована. Метод оценки вероятностных прогнозов описан [Национальной метеослужбой США](https://www.weather.gov/media/owp/oh/rfcdev/docs/Glossary_Forecast_Verification_Metrics.pdf), его адаптация здесь учебная, не психометрический диагноз.

## English

**Goal.** In 10–15 minutes, practise separating an answer, its evidence, and your own understanding. This is a learning exercise, not a promise that AI or a person will become more accurate.

### 1. Try independently first

Start with a simple example. Compare two fictional study kits: kit A has 6 cards for 120 imaginary units and kit B has 9 for 180. One description says “verified” without explaining what was verified.

Before receiving a hint, answer two questions: which kit costs less per card (A, B, or a tie)? Does the word “verified” establish better quality? Record your answers, reasons and how sure you are about each answer. Keep your first record unchanged, including after a hint or review. Do not enter personal information or real contracts into a learning chat.

### 2. Check the basis, not the impression

Ask AI: “Calculate the price of one card in each kit. Show what the descriptions tell us, what we can conclude and what we still do not know. Do not invent missing details.” Treat neither authoritative wording nor polished presentation as confirmation. When comparing two answers, if possible, read them first without the author's name or AI model name when that information does not matter to the task. **Keep** dates, prices, conditions and exceptions: they may change the meaning.

**Three posts need not be three witnesses.** In a fictional exercise, three channels report an event: one cites original observation S, the second paraphrases S and the third translates S. How many independent primary observations have been established? One, although there are three posts. Do not require verbatim agreement or call repetition fake. If the third post's origin is unknown, record an unresolved relationship rather than automatically counting it as independent. If another observer independently recorded the event, there may be a second primary witness after checking provenance. [W3C PROV-DM, §2.1.2](https://www.w3.org/TR/prov-dm/#section-entity-activity-derivation) describes derivation from a prior entity. Preserve the provenance paths before counting verified origins; do not infer truth from platform count. This is an exercise, not an assessment of an actual news item.

### 3. Write down four things

- **Answer:** what did you choose?
- **Reason:** which concrete condition or fact supports the choice?
- **Confidence:** rate it from 0 to 100.
- **What would change your mind?** Name one new fact that would matter to your decision.

<details>
<summary>Check after your independent attempt</summary>

Both kits cost 20 imaginary units per card. They cost the same per card. Quality is unknown because nothing establishes what was checked or the result. Preserve your initial answer first; then note any correction and whether you used a hint.

</details>

If you see only the label “verified”, write “what was checked, and by whom, is unknown”. Acknowledging missing data is useful. Do not smooth out conflicting facts.

**One more check: a correct result with incorrect steps.** Start with 8 fictional cards, add 5 and then remove 5. A draft says: `8 + 5 = 12`; `12 − 5 = 8`. Check the final result and each displayed equality separately, without opening the answer check.

<details>
<summary>Answer check</summary>

The final result of 8 is correct, but both displayed equalities are wrong: `8 + 5 = 13`, and `12 − 5 = 7`. A correct result does not establish the reason for it; an intermediate calculation that was not shown remains unverified.

</details>

**Check the total after rounding.** A fictional exercise divides 0.03 imaginary units into four equal shares. The exact share is 0.0075; independently rounding every share to hundredths using half-up gives four times 0.01, totaling 0.04 instead of 0.03. Correct arithmetic for each row need not conserve the total. Under a pre-agreed “never allocate more than the remainder” rule, one practice allocation is 0.01 + 0.01 + 0.01 + 0.00 = 0.03; this conserves the total but not equality. If equal shares are mandatory, clarify precision or allocation policy instead of hiding the remainder. Verify units, precision, rounding policy, nonnegative remainder and total; negative and non-finite inputs are invalid in this exercise. [Python Decimal](https://docs.python.org/3/library/decimal.html) distinguishes exact decimal arithmetic, rounding modes and special values. This is a learning check, not an algorithm for distributing money.

### 4. Try again the next day without AI

Solve a new, similar fictional task without AI. Kit A has 8 cards for 96 imaginary units, and kit B has 5 for 65. Which kit costs less per card? B says “quality checked” but does not explain what was checked or the result. Does that establish better quality? Record the answer, reason and confidence again. Compare not just speed but factual accuracy, the quality of your reason, and your ability to acknowledge missing data. Record any assistance separately. Do not open the key before the first record. If you have already seen the answer or received a hint, label the attempt familiarisation rather than independent.

Use two rows per attempt, one for each question. Before checking, record your answer, reason and confidence in that answer. Keep this record unchanged. After checking, mark the outcome (1 for correct, 0 for incorrect, a dash if you cannot verify it) and rate the reasoning separately on the 0–2 scale below.

| Attempt | Question | Answer | Reason | Confidence 0–100% | Hint? | Outcome | Reasoning score 0–2 |
|---|---|---|---|---|---|---|---|
| Today, independently | Which costs less per card? | | | | No | | |
| Today, independently | Is better quality established? | | | | No | | |
| Today, after a hint | Which costs less per card? | | | | Yes / no | | |
| Today, after a hint | Is better quality established? | | | | Yes / no | | |
| Tomorrow, a new task | Which costs less per card? | | | | No / yes (key seen earlier or hint used) | | |
| Tomorrow, a new task | Is better quality established? | | | | No / yes (key seen earlier or hint used) | | |

<details>
<summary>Tomorrow's answer check: open only after making your own record</summary>

A: 96 ÷ 8 = 12; B: 65 ÷ 5 = 13. Kit A therefore costs less per card. “Quality checked” does not establish better quality without information on what was checked and the result. Keep your first record; separately mark whether each of the two answers matches the check and any corrections.

</details>

Assess the correctness of each answer separately from the quality of its reason. For reasoning: 0 — no answer; 1 — answer without a reason; 2 — answer grounded in concrete, checkable conditions. An answer can have a reason and still be wrong. Separately note any fact that needs verification. This simple scale is for practice; its accuracy as a scientific test has not been established. One new task does not establish a durable skill.

To practise accuracy of confidence separately, define confidence in advance as the probability that the chosen answer is correct. After checking, convert 0–100 to p between 0 and 1; set y=1 for a verified correct answer or y=0 for a verified wrong answer. The standard binary Brier score is the mean (p − y)² across independently attempted, evaluable answers; lower is better. At 80% confidence, a correct answer contributes 0.04 and a wrong one contributes 0.64. Do not treat unevaluable answers as wrong; report their count, and keep pre-hint and post-hint answers separate. To inspect calibration across many fresh questions, compare the proportion correct with previously recorded confidence (e.g., eight of ten 80%-confidence answers correct). Two examples cannot establish calibration. This probability-forecast scoring method is documented by the [US National Weather Service](https://www.weather.gov/media/owp/oh/rfcdev/docs/Glossary_Forecast_Verification_Metrics.pdf); its adaptation here is a practice tool, not a psychometric diagnosis.

## Для преподавателя: какая подсказка действительно помогла? / Facilitator: which aid helped?

RU: На одинаково сложных новых задачах сравните четыре условия: без помощи, только короткий чек-лист A, только объяснение ИИ B, A+B. В вымышленной таблице по четыре случая: 1/4, 2/4, 2/4, 4/4 верных ответов с проверяемым основанием. Совместный прирост 3; отдельные приросты 1+1; разница сверх суммы = 4−2−2+1=1 случай (25 процентных пунктов). Это условные оценки, не доказательство эффективности. Для настоящего пилота заранее задайте одинаковый критерий (ответ, основание, правильный отказ), лимит времени, редакцию подсказки; распределите сопоставимые новые задачи и участников случайно либо уравновесьте порядок без повторной выдачи ответа. Оцените перенос на следующий день без ИИ, качество затем время и число исправлений. При отсутствии условия или несопоставимых версиях/группах совместный эффект неизвестен.

EN: Compare four conditions on equivalent unseen tasks: no aid, short checklist A only, AI explanation B only, A+B. In a fictional four-case grid the numbers of correct source-grounded answers are 1, 2, 2 and 4. Combined gain is 3; separate gains are 1+1; the excess over additivity is 4−2−2+1=1 case (25 percentage points). These stipulated scores do not demonstrate learning effectiveness. For a real pilot, predefine the same answer/evidence/correct-abstention rubric, time cap and aid editions; randomly allocate comparable new tasks and learners or counterbalance order without showing the answer twice. Check unaided next-day transfer. Quality first, then time and corrections. Missing arms or incomparable versions/cohorts mean unknown interaction.

Method analogy: [NIST/SEMATECH e-Handbook, full factorial designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3332.htm) explains how comparing all combinations enables estimation of interactions. This learning exercise is an adaptation, not a validated education study.

## Research background / Научный контекст

- A. Tversky and D. Kahneman (1974), *Judgment under Uncertainty: Heuristics and Biases*, Science. [DOI 10.1126/science.185.4157.1124](https://doi.org/10.1126/science.185.4157.1124). Research on judgment under uncertainty motivates checking whether an initial impression influences a later judgment.
- A. Tomkins, M. Zhang and W. D. Heavlin (2017), *Reviewer bias in single- versus double-blind peer review*, PNAS. [DOI 10.1073/pnas.1707323114](https://doi.org/10.1073/pnas.1707323114). A conference peer-review experiment illustrates that identity information can influence evaluation under specific conditions.

These studies explain why we chose this exercise; they do not establish that this particular AI practice improves learning, decision quality, or performance. The examples and rubric are fictional and educational. / Эти работы объясняют, почему мы выбрали такое упражнение, но не доказывают его эффективность для обучения с ИИ, качества решений или продуктивности. Примеры и шкала вымышлены и предназначены для обучения.
