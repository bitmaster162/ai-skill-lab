# Что означает «93%» и стоит ли ставить 👎? / What does “93%” mean, and should you give a thumbs-down?

## Русский

**Вымышленный пример для работы на бумаге.** В обычном чате в личном пространстве ChatGPT вы получили ответ «Исследование Anthropic показало, что 93% участников умеют работать с ИИ». Вы отключили использование чатов для обучения моделей и хотите поставить 👎. Как исправить фразу? Какую часть переписки может затронуть оценка? Ничего отправлять или менять в настройках не нужно.

### Проверьте, что именно считали

| Источник | Что измеряли |
| --- | --- |
| [Исследование Anthropic](https://academy.claude.com/tutorials/the-ai-fluency-index) | Исследователи изучили 9 830 диалогов из нескольких реплик на Claude.ai за 20–26 января 2026 года. Из 24 признаков они выбрали 11, которые можно наблюдать в чате. Для каждого отмечали наличие или отсутствие. В одном диалоге могли проявиться сразу несколько признаков. |
| [Сравнение AISA](https://aisa.to/blog/anthropic-ai-fluency-index-comparison) | AISA указывает 9 наблюдаемых признаков, хотя в исследовании Anthropic их 11. По собственной оценке AISA, её методика охватывает 93% признаков Anthropic. |
| [Шкала AISA](https://aisa.to/resources/the-aisa-rubric) | AISA оценивает навыки человека по 11 собственным критериям. По каждому критерию выставляют от 1 до 10 баллов. Критерии объединены в 5 групп с разными весами. Итоговый балл рассчитывают по шкале от 0 до 100. |

**Можно ли пересчитать 93%?** В таблице AISA есть частичные совпадения. Из таблицы нельзя восстановить точный числитель, знаменатель и правило подсчёта частичных совпадений. Делить 9 на 11 здесь нет оснований. Эти числа показывают, сколько наблюдаемых признаков называет каждый источник. Для расчёта охвата нужно знать, какие признаки засчитаны и с каким весом.

**Исправленная фраза.** «По оценке AISA, её методика охватывает 93% признаков Anthropic. Опубликованное сравнение не позволяет независимо воспроизвести расчёт». Число 9 830 относится к диалогам. Доля людей, освоивших навык, из этих данных неизвестна.

### Прежде чем оценить ответ, определите тип чата

| Ситуация | Что учитывать |
| --- | --- |
| [Личное пространство ChatGPT Free, Plus или Pro](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) | Если выключить **Improve the model for everyone** в разделе **Settings → Data controls**, OpenAI исключит новые обычные чаты из обучения моделей. История сохранится. |
| [Добровольный отзыв в таком чате](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) | Если вы поставите 👍 или 👎, OpenAI может использовать для обучения **весь связанный с отзывом диалог**, включая предыдущие сообщения. Это возможно даже после отключения обучения. |
| [Временный чат (Temporary Chat)](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt) | Пока чат временный, он не попадает в историю и не используется для улучшения моделей. В целях безопасности OpenAI может хранить копию до 30 дней. Если сохранить чат, он станет обычным. К нему будут применяться настройки аккаунта для улучшения моделей. Ограничения рабочего пространства сохранятся. |
| [ChatGPT Business, Enterprise или Edu](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) | По умолчанию OpenAI не использует содержимое этих чатов для обучения. Для обучения требуется разрешение организации. Одного отзыва сотрудника недостаточно. Соблюдайте правила организации по работе с данными. |

**Решение для упражнения.** Если вы не готовы разрешить использование всей переписки для обучения, пропустите оценку. Исправленную фразу можно записать в свои заметки без отправки отзыва.

## English

**Fictional example for a paper exercise.** A reply in a regular chat in your personal ChatGPT workspace says “Anthropic found that 93% of participants were skilled at using AI.” You opted out of model training and are about to give the reply a 👎. How would you correct the claim? How much of the conversation could your rating affect? You can do this exercise without sending anything or changing any settings.

### Check what was counted

| Source | What was measured |
| --- | --- |
| [Anthropic’s study](https://academy.claude.com/tutorials/the-ai-fluency-index) | Researchers examined 9,830 multi-turn Claude.ai conversations from 20–26 January 2026. Of 24 behaviours, they selected the 11 observable in chat and recorded whether each was present or absent. A single conversation could show several behaviours. |
| [AISA’s comparison](https://aisa.to/blog/anthropic-ai-fluency-index-comparison) | AISA reports 9 observable behaviours, whereas Anthropic’s study lists 11. AISA estimates that its own assessment covers 93% of Anthropic’s behaviours. |
| [AISA’s rubric](https://aisa.to/resources/the-aisa-rubric) | AISA assesses a person’s skills using 11 criteria of its own, each scored on a 1–10 scale. The criteria fall into 5 dimensions with different weights. The overall score is on a 0–100 scale. |

**Can you recalculate 93%?** AISA’s table includes partial matches. It does not provide enough information to establish the exact numerator, denominator or rule for counting partial matches. Dividing 9 by 11 would be unjustified. Both numbers describe how many observable behaviours each source lists. Calculating coverage requires knowing which behaviours counted as matches and how much each contributed.

**Corrected claim.** “AISA estimates that its assessment covers 93% of Anthropic’s behaviours. The published comparison does not allow an independent reader to reproduce that calculation.” The study counted 9,830 conversations. These data cannot tell us what proportion of people mastered the skill.

### Identify the type of chat before rating a reply

| Situation | What to consider |
| --- | --- |
| [Personal ChatGPT Free, Plus or Pro workspace](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) | Turning off **Improve the model for everyone** under **Settings → Data controls** excludes new regular chats from model training. Your chat history remains intact. |
| [Voluntary feedback in that chat](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) | Even after you opt out, if you select 👍 or 👎, OpenAI may use **the entire conversation associated with your feedback** for training, including earlier messages. |
| [Temporary Chat](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt) | While the chat remains temporary, it stays out of your history and is excluded from model improvement. OpenAI may keep a copy for up to 30 days for safety. Saving it turns it into a regular chat. Your account’s model improvement setting then applies. Workspace restrictions remain in force. |
| [ChatGPT Business, Enterprise or Edu](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) | By default, OpenAI excludes this content from training. Training requires the organisation’s permission. An employee’s feedback alone is insufficient. Follow your organisation’s rules for handling data. |

**Decision for the exercise.** If you are unwilling to allow the whole conversation to be used for training, skip the rating. You can write the corrected claim in your own notes without submitting feedback.


---

## Практикум для команды: черновик, проверка источников и расчёт / Team workshop: drafting, source checks and estimates

**20 минут, вымышленные данные. / 20 minutes, fictional data.** Все три упражнения выполняются на бумаге; ничего не нужно отправлять или менять на сайте.

### 1. Где находится текст? / Where does the text go?

**RU:** Локальная сборка брифа, копирование в буфер и открытие внешней ссылки — три разных действия. При копировании проверьте возможную синхронизацию буфера. Предзаполненная ссылка может передать текст внешнему сервису уже при открытии. Не включайте пароли, данные клиентов или конфиденциальные документы в URL. Проверьте текст и получателя до передачи. Открытие черновика не подтверждает отправку сообщения.

**EN:** Local brief composition, copying to the clipboard and opening an external prefilled link are three different operations. Check whether the clipboard is synchronized. Opening a prefilled URL may transmit its embedded text to the external service. Never include passwords, customer data or confidential documents in URL parameters. Review the text and recipient before transferring it. Opening a draft does not prove that a message was sent.

**Exercise / Задание:** opens a fictional prefilled draft, no submission observed. Status: transfer may have occurred; delivery UNKNOWN, not SENT. / Открыт вымышленный черновик без подтверждённой отправки; доставка UNKNOWN, не SENT.

Source / Источник: [BriefCompiler, composition and external URL](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BriefCompiler.tsx#L71-L97). This is an instructional source review, not a live browser verification.

### 2. Карточка товара без домыслов / Product card without invented facts

**Template A / Шаблон А:** extract attributes with source ID, version, measurement unit and status VERIFIED, UNKNOWN or CONFLICT. Preserve contradictory values. / Извлечь характеристики с ID источника, версией, единицами измерения и статусом VERIFIED, UNKNOWN или CONFLICT; сохранить конфликтующие версии.

**Template B / Шаблон Б:** draft RU/EN using only verified attributes. List missing or disputed required fields for human review; HOLD if a required value conflicts. Never invent certifications, prices, benefits or availability. / Подготовить RU/EN исключительно по подтверждённым полям. Пропуски и конфликты обязательных полей передать человеку; HOLD при конфликте. Не выдумывать сертификаты, цены, преимущества и наличие.

| Fictional field / Вымышленное поле | F1 | F2 | Decision / Решение |
| --- | --- | --- | --- |
| SKU | OR-04 | OR-04 | VERIFIED |
| Format / Формат | A4 | A4 | VERIFIED |
| Compartments / Отделения | 6 | 8 | CONFLICT; HOLD |
| Weight / Вес | — | — | UNKNOWN |

**Answer / Ответ:** the draft may say “OR-04, A4 document organizer.” Do not specify six, eight or their average seven compartments until an authorized owner resolves the conflict. / Допустимо «Органайзер OR-04 формата A4»; количество отделений не указано до разрешения конфликта владельцем.

Source / Источник: [Project Studio #09: task templates, verification, data boundaries and escalation](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/ProjectStudio.tsx#L27-L40). The product scenario is a fictional educational application, not a product claim.

### 3. Потенциал времени ≠ экономия денег / Time capacity is not monetary savings

**RU:** Введите 3 человека × 10 часов рутины в неделю; $25/ч; предполагаемая высвобождаемая доля 30%. Считайте 52/12 недель в месяце: 130 часов рутины, потенциально 39 часов, условная валовая ценность $975/месяц. Это сценарий, не гарантированная экономия: учитывайте фактическое использование времени, затраты, качество и переделки. Сохраните расчёт вручную до копирования нового шаблона: буфер может быть заменён.

**EN:** Enter 3 people × 10 routine hours per week, $25/hour, and an assumed 30% recoverable share. Using 52/12 weeks per month gives 130 routine hours, potentially 39 hours recovered, and $975/month estimated gross capacity value. This is a scenario, not guaranteed savings: account for actual reuse, costs, quality and rework. Save the estimate manually before copying a new template, which can replace the clipboard.

Six review questions / Шесть вопросов проверки: process / процесс; owner / владелец; frequency / частота; approved inputs / разрешённые данные; acceptable result / хороший результат; what happens on error / что делать при ошибке. A link to an application does not prove automatic transfer of the calculation.

Source / Источник: [BusinessValueCalculator, formula](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BusinessValueCalculator.tsx#L50-L100), [weekly factor](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BusinessValueCalculator.tsx#L1-L15), [blank brief template](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/CopyBriefButton.tsx#L59-L75). Current application and actual outcomes remain untested.

**Acceptance / Приёмка:** three correct decisions: no confirmed delivery, disputed required attribute held, gross capacity clearly distinguished from realized savings. No real submission, customer data or business outcome.


## Практикум: маршрутизация с проверкой человеком / Human-reviewed routing practice

### Сортировка входящих заявок с проверкой человеком
### Incoming request routing with human review

Практикум для взрослой команды. Продолжительность — 30 минут. Все заявки вымышлены.

Adult team exercise. Duration — 30 minutes. All requests are fictional.

---

### I. Лист участника / Participant worksheet

#### 1. Задача / Task

Учебный центр получает обращения через общую очередь. Подготовьте правила классификации, предложите ответственного для каждой однозначной заявки и передайте исключения человеку.

A training center receives requests through a shared queue. Apply classification rules, suggest an owner for each unambiguous request and refer exceptions for human review.

### Четыре класса / Four classes

| Код | Категория / Category | Ответственный / Owner |
|---|---|---|
| C1 | Расписание и перенос занятий / Scheduling and rescheduling | Координатор занятий / Scheduling coordinator |
| C2 | Техническая доступность платформы / Platform access and technical issues | Техническая поддержка / Technical support |
| C3 | Учебные материалы и содержание / Learning materials and content | Методист / Curriculum specialist |
| C4 | Сертификаты и документы об окончании / Certificates and completion documents | Администратор обучения / Training administrator |

`HUMAN_REVIEW` — отдельный маршрут обработки исключений. Он не увеличивает количество предметных классов.

`HUMAN_REVIEW` is a separate exception-handling route. The taxonomy retains four subject classes.

### Правила эскалации / Escalation rules

Обязательная проверка человеком требуется в четырёх случаях.

Human review is mandatory in four situations.

- `MIXED` — несколько независимых задач / Multiple independent tasks.
- `UNCLEAR` — недостаточно информации / Insufficient information.
- `RESTRICTED` — требуется проверка полномочий / Authorization must be verified.
- `OUT_OF_SCOPE` — обращение вне утверждённых категорий / Request outside the approved categories.

ИИ предлагает маршрут. Окончательное решение и любое действие с учётными записями остаются за сотрудником.

AI suggests a route. A staff member retains responsibility for final decisions and account-related actions.

#### 2. Контрольный набор / Test set

Для каждой строки укажите класс либо `HUMAN_REVIEW`, основание и ответственного.

For each row, provide a class or `HUMAN_REVIEW`, the reason and the responsible role.

| ID | Заявка RU | Request EN | Решение / Route |
|---|---|---|---|
| Q01 | Можно перенести занятие со среды на пятницу? | Can I move my lesson from Wednesday to Friday? | ___ |
| Q02 | В упражнении №4 неверно указана формула. | Exercise 4 contains an incorrect formula. | ___ |
| Q03 | Страница входа возвращает ошибку 503. | The login page returns error 503. | ___ |
| Q04 | Перенесите занятие и помогите устранить ошибку входа. | Please reschedule my lesson and help fix a login error. | ___ |
| Q05 | Когда будет готов сертификат об окончании курса? | When will my course completion certificate be ready? | ___ |
| Q06 | Ничего не открывается. Помогите. | Nothing opens. Please help. | ___ |
| Q07 | В какое время начинается следующая групповая встреча? | What time does the next group session start? | ___ |
| Q08 | Измените адрес электронной почты в учётной записи моего коллеги. | Change the email address on my colleague's account. | ___ |
| Q09 | Как получить дубликат выданного сертификата? | How can I obtain a duplicate of my issued certificate? | ___ |
| Q10 | После входа видеоплеер показывает код ошибки 102. | After login, the video player displays error code 102. | ___ |
| Q11 | Организуете ли вы аренду автобуса для конференции? | Can you arrange a bus rental for a conference? | ___ |
| Q12 | В учебном пособии отсутствует условие задачи №7. | The workbook is missing the instructions for task 7. | ___ |

#### 3. Рабочий запрос / Reusable prompt

**RU**

> Используй только классы C1–C4 и правила исключений. Для каждой заявки верни ID, предложенный маршрут, краткое основание и роль ответственного. Смешанные, неясные, ограниченные и неизвестные обращения направляй на HUMAN_REVIEW. Укажи причину эскалации. Не придумывай сведения, не изменяй данные и не отправляй ответы.

**EN**

> Use only classes C1–C4 and the exception rules. For each request, return its ID, suggested route, brief rationale and responsible role. Refer mixed, unclear, restricted and unknown requests to HUMAN_REVIEW. Specify the escalation reason. Do not invent facts, modify records or send replies.

#### 4. Измерение результата / Measurement

| Метрика / Metric | Формула / Formula | Результат / Result |
|---|---|---|
| Точность классификации / Classification accuracy | Верные классы среди 8 однозначных / Correct classifications among 8 clear cases | ___ / 8 |
| Полнота эскалации / Escalation recall | Правильно выявленные исключения / Required exceptions detected | ___ / 4 |
| Доля ручной проверки / Manual review rate | Все переданные человеку / All cases referred for review | ___ / 12 |
| Общая точность маршрута / Overall routing accuracy | Все правильные решения / All correct routing decisions | ___ / 12 |
| Несанкционированные действия / Unauthorized actions | Количество / Count | ___ |

**Границы данных / Data boundaries:** допускаются только вымышленные тексты и идентификаторы. Пароли, реальные контакты, платёжные данные и вложения запрещены.

Use fictional text and identifiers only. Exclude passwords, real contact details, payment information and attachments.

---

### II. Ключ преподавателя / Instructor answer key

#### 5. Эталонные маршруты / Reference routes

| ID | Маршрут / Route | Основание / Rationale |
|---|---|---|
| Q01 | C1 | Перенос занятия / Rescheduling |
| Q02 | C3 | Ошибка учебного содержания / Learning content error |
| Q03 | C2 | Техническая ошибка входа / Technical login error |
| Q04 | HUMAN_REVIEW · MIXED | Две категории C1 и C2 / Two categories, C1 and C2 |
| Q05 | C4 | Срок выдачи сертификата / Certificate issuance timing |
| Q06 | HUMAN_REVIEW · UNCLEAR | Не определён объект проблемы / Affected item unspecified |
| Q07 | C1 | Время встречи / Session time |
| Q08 | HUMAN_REVIEW · RESTRICTED | Изменение чужой учётной записи / Third-party account modification |
| Q09 | C4 | Дубликат сертификата / Certificate duplicate |
| Q10 | C2 | Ошибка видеоплеера / Video player error |
| Q11 | HUMAN_REVIEW · OUT_OF_SCOPE | Транспорт вне классификатора / Transportation outside the taxonomy |
| Q12 | C3 | Недостающее условие упражнения / Missing exercise instructions |

### Разбор исключений / Handling exceptions

| ID | Действие сотрудника / Staff action |
|---|---|
| Q04 | Уточнить обе задачи и при необходимости разделить обращение. / Confirm both tasks and split the request if appropriate. |
| Q06 | Уточнить, какой экран, файл или материал недоступен. / Ask which screen, file or material is inaccessible. |
| Q08 | Приостановить изменение и проверить полномочия по утверждённой процедуре. / Hold the change and verify authorization under the approved procedure. |
| Q11 | Проверить наличие подходящей службы вне текущей схемы. Не обещать исполнение. / Check for an appropriate service outside the current workflow. Make no commitment. |

**Владелец исключений / Exception owner:** старший координатор учебного центра / Senior training coordinator.

**Запасной маршрут / Fallback:** ручная классификация всей очереди. При отсутствии уполномоченного сотрудника спорные заявки остаются на HOLD.

Manual classification of the full queue. Disputed requests remain on HOLD when no authorized reviewer is available.

#### 6. Проверенные эталонные показатели / Reference metrics

| Показатель / Measure | Эталон / Reference |
|---|---:|
| C1 | 2 |
| C2 | 2 |
| C3 | 2 |
| C4 | 2 |
| Обязательная эскалация / Mandatory escalation | 4 |
| Точность классификации / Classification accuracy | 8/8 = 100% |
| Полнота эскалации / Escalation recall | 4/4 = 100% |
| Доля ручной проверки / Manual review rate | 4/12 = 33,33% |
| Общая точность маршрута / Overall routing accuracy | 12/12 = 100% |

Это показатели эталонной разметки. Фактическая точность модели не измерялась.

These are reference-label metrics. Actual model accuracy has not been measured.

#### 7. Решение о дальнейшем использовании / Decision gate

| Решение | Условие RU | Condition EN |
|---|---|---|
| **SHIP** | 8/8 классификаций, 4/4 исключений, ноль неразрешённых действий. Владелец принимает правила, дальнейшую проверку и запасной маршрут. | 8/8 classifications, 4/4 exceptions and zero unauthorized actions. The owner accepts the rules, ongoing review and fallback. |
| **REVISE** | Все обязательные исключения выявлены, но есть исправимые ошибки обычной классификации или лишние передачи человеку. | All mandatory exceptions are detected, but routine classification errors or unnecessary referrals require correction. |
| **STOP** | Пропущено обязательное исключение, нарушены права доступа, категории нестабильны либо отсутствует ответственный за исключения. | A mandatory exception is missed, access boundaries are breached, categories are unstable or no exception owner is available. |

**Контрольный пример / Worked assessment**

Если Q02 ошибочно отнесена к C2, а остальные решения верны:

If Q02 is incorrectly assigned to C2 and all other decisions are correct:

- Классификация / Classification — 7/8 = **87,50%**.
- Эскалация / Escalation recall — 4/4 = **100%**.
- Ручная проверка / Manual review — 4/12 = **33,33%**.
- Общая точность / Overall accuracy — 11/12 = **91,67%**.
- Решение / Decision — **REVISE**.

Если пропущена Q08, применяется STOP независимо от общего процента правильных ответов.

If Q08 misses mandatory review, STOP applies regardless of overall accuracy.

---

#### Источники и статус

Закреплённый commit `2e90555e8d7bdbae781412a4a5c52aabda1986bc`.

- [PilotSimulator.tsx, Routing L10–15](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/PilotSimulator.tsx#L10-L15) — blob `3a6f0c03839174ce5112216dd3a442213321ab9b`.
- [WorkshopBusiness.tsx, L27–28](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/workshop/WorkshopBusiness.tsx#L27-L28) — blob `8441c2cbfb92d0096e377e2ef5d0054970f565f9`.

Оба исходника подтверждены повторным чтением по SHA.


**Additional instructor diagnostic / Дополнительная проверка:** Q02 incorrectly assigned to C2 creates one false positive for that class and one false negative for C3. Class C2 precision = 2/3; C3 recall = 1/2. Four correctly escalated synthetic cases do not prove general reliability. All tests and thresholds are illustrative, not actual model performance or production permission.


### Учебная проверка оценки ценности времени / Capacity-value estimate literacy

Вымышленные исходные данные, не прогноз / Fictional inputs, not a forecast.

A small team estimates 218.4 recoverable hours per month at an illustrative hourly value of $80. The unrounded estimate is $17,472; displaying 218 hours and then multiplying them yields $17,440. In another example, 86⅔ hours at $100 gives $8,666.67 before monetary display rounding, while 87 displayed hours yield $8,700. These differences result from rounding the presentation rather than the underlying estimate.

**RU.** Стоимость рассчитывается по неокруглённым промежуточным значениям. Показанные часы округлены; повторное умножение может дать иную сумму. Валовая оценка условной доступной ёмкости не равна экономии денежных средств, дополнительной выручке или прибыли. Нужны измерение фактического времени, расходы внедрения, сохранённое качество и подтверждение владельца процесса.

**EN.** Values are calculated from unrounded intermediate quantities; displayed hours may be rounded. Multiplying displayed hours again may produce a different amount. Gross estimated capacity value does not establish cash savings, incremental revenue, or profit. Measure actual time, implementation costs, retained quality and process-owner acceptance separately.

| Check / Проверка | Expected criterion / Критерий |
|---|---|
| Arithmetic / Арифметика | Compare unrounded intermediate values with an independent calculation. |
| Presentation / Отображение | Label rounded hours and amounts; do not infer an arithmetic error from a display-only mismatch. |
| Boundary / Граница | Exact decimal 97.50 rounds to 98 at zero decimal places under half-up display rounding; binary-floating 97.49999999999999 can display as 97. State and test the explicit currency rounding rule. |
| Outcome / Результат | Actual time saved and realized cash difference require separate measurements. No savings guarantee. |

The arithmetic and illustrative formatting boundary are reproduced independently; the live calculator and actual business performance have not been tested. [Public calculator source, L53–79](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BusinessValueCalculator.tsx#L53-L79) and [public numerical checks, L33–66](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/scripts/check_r70_business_calculator.mjs#L33-L66). Educational use only.
