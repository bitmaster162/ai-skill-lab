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
