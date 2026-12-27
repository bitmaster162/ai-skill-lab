# Как проверить ответ ИИ · Лист ученика / Checking an AI answer · Learner worksheet

## Русский

**Лист ученика.** Выберите один язык. Задания в обоих разделах одинаковы. За 10–15 минут потренируйтесь отделять ответ от его обоснования и замечать, что вы сами понимаете и в чём уверены. К заданию 4 вернитесь завтра.

### 1. Сначала решите сами

Сравните два вымышленных учебных набора. В наборе A 6 карточек за 120 условных единиц, в наборе B — 9 за 180. В одном из описаний есть слово «проверено», но не указано, что именно проверяли.

1. В каком наборе одна карточка обходится дешевле (A, B или одинаково)?
2. Доказывает ли слово «проверено», что качество лучше?

До подсказки заполните первые две строки таблицы в разделе 4. Для каждого ответа запишите причину и уверенность от 0 до 100%. Сохраните первую запись без изменений. Не отправляйте личные сведения или настоящие договоры в учебный чат.

### 2. Проверьте основания

После самостоятельной записи можно использовать такой запрос к ИИ.

> «Посчитай цену одной карточки в каждом наборе. Покажи, что известно из описания, какой вывод можно сделать и чего мы пока не знаем. Не придумывай недостающие сведения».

Запишите ответы на оба вопроса после подсказки в следующих двух строках. Отметьте использованную подсказку и все исправления.

Проверьте, на какие факты опирается ответ, даже если он звучит уверенно и хорошо оформлен. Если личность автора и название ИИ не важны, сначала сравните два ответа без этих сведений. Сохраните даты, цены, условия и исключения. Какие сведения о проверке вам нужны? Запишите противоречия отдельно.

**Откуда взялись сообщения?** В вымышленном примере три канала сообщают об одном событии. Первый ссылается на исходное наблюдение S, второй пересказывает S своими словами, третий переводит S. Для каждого сообщения проследите путь к источнику. Сколько независимых первичных наблюдений здесь подтверждено? Что запишете, если источник третьего сообщения неизвестен? Как изменится счёт, если вы проверите происхождение записи другого независимого наблюдателя? Сравните связи между источниками, даже если формулировки различаются. Какие основания у вас есть для проверки достоверности помимо числа публикаций? Происхождение материалов описано в [W3C PROV-DM, §2.1.2](https://www.w3.org/TR/prov-dm/#section-entity-activity-derivation).

### 3. Запишите четыре вещи

- Что вы выбрали?
- Какое конкретное условие или факт поддерживает выбор?
- Насколько вы уверены в ответе по шкале от 0 до 100?
- Что изменило бы решение? Назовите один новый факт, который действительно имеет значение.

**Проверьте ход расчёта.** Было 8 вымышленных карточек, добавили 5, затем убрали 5. В черновике записаны два шага `8 + 5 = 12` и `12 − 5 = 8`. Сколько карточек осталось по условию? Проверьте отдельно итог и каждое показанное равенство. Какие шаги вы могли бы проверить, если бы часть расчёта скрыли?

**Проверьте округление.** Разделите 0,03 условной единицы на четыре равные доли. Найдите точную долю. Округлите каждую отдельно до сотых по правилу half-up (при ровной половине округляйте вверх). Чему равна сумма? Сравните её с исходным количеством. Попробуйте другое заранее заданное правило «не распределять больше остатка». Какие требования выполняет ваш вариант? Если равенство обязательно, какую точность или правило распределения вы предложите? Покажите остаток. Проверьте единицы, точность, округление, неотрицательность остатка и итог. Принимайте только конечные неотрицательные числа. Это учебная задача без реальных денег. См. [Python Decimal](https://docs.python.org/3/library/decimal.html).

### 4. Проверьте себя на следующий день без ИИ

Завтра решите новую задачу самостоятельно. Набор A содержит 8 карточек за 96 условных единиц, набор B — 5 за 65. Какой набор дешевле за одну карточку? У B написано «качество проверено», но не указано, что проверяли и каков результат. Доказывает ли это лучшее качество?

Снова запишите ответ, обоснование и уверенность по каждому вопросу до сверки. Если вы уже видели ответ или получили подсказку, пометьте попытку как ознакомительную. Сравните точность фактов, обоснования, умение замечать недостаток данных и время выполнения.

**Таблица для записи.** Заполняйте две строки на попытку. Сначала сохраните ответы. После сверки с преподавателем отметьте результат (1 — верно, 0 — неверно, прочерк — проверить нельзя), исправления и отдельный балл за обоснование.

| Попытка | Вопрос | Ответ | Обоснование | Уверенность 0–100% | Подсказка? | Результат | Балл за обоснование 0–2 |
|---|---|---|---|---|---|---|---|
| Сегодня, самостоятельно | Где карточка дешевле? | | | | Нет | | |
| Сегодня, самостоятельно | Доказано ли лучшее качество? | | | | Нет | | |
| Сегодня, после подсказки | Где карточка дешевле? | | | | Да / нет | | |
| Сегодня, после подсказки | Доказано ли лучшее качество? | | | | Да / нет | | |
| Завтра, новая задача | Где карточка дешевле? | | | | Нет / да (ключ уже видели или была подсказка) | | |
| Завтра, новая задача | Доказано ли лучшее качество? | | | | Нет / да (ключ уже видели или была подсказка) | | |

**Оцените обоснование отдельно.** Поставьте 0, если ответа нет, 1, если ответ есть без основания, и 2, если ответ связан с конкретными проверяемыми условиями. Даже обоснованный ответ может оказаться неверным. Укажите факт, который требует проверки. Эта шкала предназначена для практики. Её точность как научного теста не проверена. Одна новая задача не доказывает устойчивый навык.

**По желанию проверьте уверенность.** Заранее определите её как вероятность правильности своего ответа. Переведите 0–100% в p от 0 до 1. После сверки обозначьте верный ответ y=1, неверный y=0. Оценка Брайера — среднее (p − y)² по независимым проверяемым попыткам. Чем меньше, тем лучше. Каков вклад ответа с уверенностью 80% при каждом исходе? Покажите число исключённых непроверяемых ответов. Не записывайте их как ошибки. Считайте попытки до и после подсказки отдельно. Для проверки калибровки сравните заявленную уверенность с долей верных ответов на множестве новых вопросов. Если у вас 10 новых ответов с уверенностью 80%, как проверить соответствие? Двух примеров для вывода о калибровке недостаточно. [Национальная метеослужба США](https://www.weather.gov/media/owp/oh/rfcdev/docs/Glossary_Forecast_Verification_Metrics.pdf) описывает метод для прогнозов. Здесь он адаптирован для практики без психометрической диагностики.

### Дополнительно. Как сравнить подсказки?

Сравните четыре условия на новых задачах одинаковой сложности. В этом вымышленном примере для каждого условия указана доля правильных ответов с проверяемым основанием среди четырёх попыток.

- Без помощи — 1/4.
- Только короткий чек-лист A — 2/4.
- Только объяснение ИИ B — 2/4.
- A+B — 4/4.

Как меняется число успехов по сравнению с работой без помощи при использовании каждой подсказки по отдельности и обеих вместе? На сколько случаев и процентных пунктов совместный прирост отличается от суммы отдельных? Что можно заключить при пропуске условия или несопоставимых версиях либо группах?

Опишите план проверки. Заранее задайте единый критерий для ответа, основания и обоснованного отказа, лимит времени и версии подсказок. Распределите сопоставимые новые задачи и участников случайно или уравновесьте порядок без повторного показа ответа. Предусмотрите новую задачу на следующий день без ИИ. Сначала оцените качество, затем время и число исправлений. Эти учебные числа сами по себе не устанавливают эффективность.

## English

**Learner worksheet.** Choose one language. Both sections contain the same tasks. Spend 10–15 minutes distinguishing an answer from its evidence and noticing what you understand and how confident you feel. Return to task 4 tomorrow.

### 1. Try independently first

Compare two fictional study kits. Kit A has 6 cards for 120 imaginary units and kit B has 9 for 180. One description says “verified” without explaining what was verified.

1. Which kit costs less per card (A, B, or a tie)?
2. Does the word “verified” establish better quality?

Before getting a hint, fill in the first two rows of the table in section 4. Give a reason and your confidence from 0 to 100% for each answer. Preserve your first record unchanged. Do not enter personal information or real contracts into a learning chat.

### 2. Check the evidence

After recording your own answers, you may use this prompt.

> “Calculate the price of one card in each kit. Show what the descriptions tell us, what we can conclude and what we still do not know. Do not invent missing details.”

Record your answers to both questions after the hint in the next two rows. Note any hints and corrections.

Check which facts support an answer even if it sounds confident and looks polished. If the author and AI model names are irrelevant, compare the two answers without those names first. Keep dates, prices, conditions and exceptions. What details of the verification do you need? Record conflicting facts separately.

**Where did the reports come from?** Three fictional channels report the same event. The first cites an original observation S, the second paraphrases S and the third translates S. Trace each report to its source. How many independent primary observations have been established? What would you record if the origin of the third report were unknown? How would the count change if you verified the provenance of a record made by another independent observer? Compare sources even when wording differs. What evidence can you use to assess credibility beyond the number of posts? For background on derivation, see [W3C PROV-DM, §2.1.2](https://www.w3.org/TR/prov-dm/#section-entity-activity-derivation).

### 3. Write down four things

- What did you choose?
- Which specific condition or fact supports your choice?
- How confident are you on a scale of 0 to 100?
- What would change your mind? Name one new fact that would matter to your decision.

**Check the calculation.** Start with 8 fictional cards, add 5 and remove 5. A draft shows two steps, `8 + 5 = 12` and `12 − 5 = 8`. How many cards remain according to the problem? Check the final result and each displayed equality separately. Which steps could you check if part of the calculation were hidden?

**Check rounding.** Split 0.03 imaginary units into four equal shares. Find the exact share. Round each share separately to hundredths using half-up rounding (round an exact tie up). What is the sum? Compare it with the original amount. Try a different rule agreed in advance, “never allocate more than the remainder.” Which requirements does your allocation meet? If equality is mandatory, what precision or allocation rule would you suggest? Show the remainder. Check units, precision, rounding, a nonnegative remainder and the total. Accept only finite, nonnegative numbers. This exercise uses no real money. See [Python Decimal](https://docs.python.org/3/library/decimal.html).

### 4. Try again the next day without AI

Tomorrow, solve a new problem independently. Kit A has 8 cards for 96 imaginary units, and kit B has 5 for 65. Which kit costs less per card? B says “quality checked” but does not explain what was checked or the result. Does that establish better quality?

Record each answer, reason and confidence before checking. If you already saw an answer or received a hint, mark the attempt as familiarisation. Compare factual accuracy, reasoning, the ability to notice missing information and time taken.

**Record your work.** Use two rows per attempt. Save your answers first. After reviewing with a teacher, record the outcome (1 for correct, 0 for incorrect, a dash if you cannot verify it), any corrections and a separate reasoning score.

| Attempt | Question | Answer | Reason | Confidence 0–100% | Hint? | Outcome | Reasoning score 0–2 |
|---|---|---|---|---|---|---|---|
| Today, independently | Which costs less per card? | | | | No | | |
| Today, independently | Is better quality established? | | | | No | | |
| Today, after a hint | Which costs less per card? | | | | Yes / no | | |
| Today, after a hint | Is better quality established? | | | | Yes / no | | |
| Tomorrow, a new task | Which costs less per card? | | | | No / yes (key seen earlier or hint used) | | |
| Tomorrow, a new task | Is better quality established? | | | | No / yes (key seen earlier or hint used) | | |

**Score your reasoning separately.** Give 0 for no answer, 1 for an answer without a reason and 2 for an answer grounded in specific, verifiable conditions. A reasoned answer can still be wrong. Note a fact that needs checking. This scale is for practice. Its accuracy as a scientific test has not been established. One new task cannot establish a lasting skill.

**Optional confidence check.** Define confidence in advance as the probability that your answer is correct. Convert 0–100% to p between 0 and 1. After checking, use y=1 for a correct answer and y=0 for an incorrect one. The Brier score is the mean (p − y)² across independent, evaluable attempts. Lower is better. At 80% confidence, what is the contribution for each outcome? Report how many unverifiable answers you excluded. Do not count them as errors. Keep pre-hint and post-hint attempts separate. To examine calibration, compare stated confidence with the proportion correct across many new questions. How would you check this for 10 new answers with 80% confidence? Two examples are insufficient to establish calibration. The [US National Weather Service](https://www.weather.gov/media/owp/oh/rfcdev/docs/Glossary_Forecast_Verification_Metrics.pdf) describes the forecasting method. This exercise adapts it for practice without making a psychometric assessment.

### Optional exercise. How can you compare hints?

Consider four conditions on equally difficult new tasks. The fictional figures below give the proportion of correct answers backed by verifiable reasons in four cases per condition.

- No aid — 1/4.
- Short checklist A only — 2/4.
- AI explanation B only — 2/4.
- A+B — 4/4.

What are the separate and combined gains over the no-aid condition? By how many cases and percentage points does the combined gain differ from the sum of the separate gains? What can you conclude if a condition is missing or versions or groups are incomparable?

Outline a test. Specify a common rubric for the answer, evidence and justified abstention, a time limit and the aid versions in advance. Randomly assign comparable new tasks and participants or counterbalance the order without revealing an answer twice. Include a new task the next day without AI. Assess quality first, then time and corrections. These practice numbers alone do not establish effectiveness.

## Источники и границы / Sources and limits

- [NIST/SEMATECH e-Handbook, full factorial designs](https://www.itl.nist.gov/div898/handbook/pri/section3/pri3332.htm). Сравнение сочетаний условий и их взаимодействия. / Comparing combinations of conditions and their interactions.
- A. Tversky and D. Kahneman (1974), *Judgment under Uncertainty: Heuristics and Biases*, Science. [DOI 10.1126/science.185.4157.1124](https://doi.org/10.1126/science.185.4157.1124). Как первое впечатление может влиять на суждение. / How first impressions may influence judgment.
- A. Tomkins, M. Zhang and W. D. Heavlin (2017), *Reviewer bias in single- versus double-blind peer review*, PNAS. [DOI 10.1073/pnas.1707323114](https://doi.org/10.1073/pnas.1707323114). Влияние информации об авторе в эксперименте с рецензированием. / The role of author identity in a peer-review experiment.

Эти работы объясняют выбор заданий. Эффективность данного упражнения с ИИ для обучения, принятия решений или продуктивности не установлена. Цифры и шкала служат учебными примерами.

These studies motivate the tasks. The effectiveness of this AI exercise for learning, decision-making or productivity has not been established. The numbers and rating scale are for practice.
