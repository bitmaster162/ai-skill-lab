# Один тезис — два языка: короткий редакционный чек-лист

Как сохранить смысл источника, когда из него делают короткий текст, карточку или субтитры на русском и английском.

## 1. Начните с одной точной редакции

Запишите исходную мысль или правило, название источника, дату или версию, раздел и точные слова, на которые вы опираетесь. Если документ обновился, проверьте этот фрагмент снова. Не заменяйте прежний источник похожим текстом только из-за совпадения названий.

Разделы 5.2.1 и 5.2.2 модели [W3C PROV-DM (2013)](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-derivation) разделяют происхождение производного материала и его редакции. Это помогает записывать, откуда взялась новая формулировка и как она менялась. Но такая запись сама по себе не доказывает, что исходное утверждение верно.

## 2. Сравните смысл, а не длину перевода

Для каждой языковой версии проверьте пять элементов:

- кто и что делает;
- при каком условии;
- разрешено, обязательно или запрещено;
- количество и единица;
- на кого или на что распространяется правило: не потерялись ли слова «только», «для всех» или «не».

**Вымышленный пример:** правило учебной мастерской — «Во время занятия можно прикрепить одну бумажную скрепку только к листу без надписей».

Английский вариант с тем же смыслом: “During the session, you may attach one paper clip only to a sheet without writing.”

Вариант “Attach a paper clip to any sheet” меняет разрешение на указание и убирает ограничение. Даже если он короче, это не равнозначная инструкция.

**Проценты.** Сохраняйте знаменатель, единицу, период и статус: цель или наблюдение. В вымышленном отчёте 99 из 100 успешных запросов = 99%: один запрос неуспешен, но это не обязательно минута недоступности. В другой вымышленной описи 99 из 100 минут соответствуют заранее заданному критерию: одна минута ему не соответствует. Одинаковое 99% не делает метрики взаимозаменяемыми. При 0/0 доля не определена. Перевод «99% uptime» вместо «99% successful requests» отклоните; если знаменатель или период неизвестен, отметьте UNKNOWN и запросите определение. Ни измерение, ни цель не подтверждают развёртывание, текущее состояние или право на действие. См. различие событийных и временных показателей в [Google SRE Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/#what_to_measure_using_slis).

## 3. Обновляйте обе версии после изменения источника

Если в новой редакции «лист без надписей» заменили на «неиспользованный лист», обе версии нужно перечитать и сопоставить с новой редакцией. Эти выражения могут обозначать разные листы. Не переносите прежнюю отметку проверки автоматически: сначала сверьте новые слова и условия.

Если изменилось только оформление, можно сохранить формулировку после проверки, что существенные условия не изменились. Если смысл и исходная редакция совпадают, это один тезис на двух языках, даже с разными заголовками.

## 4. Скажите, что уже проверено, а что ещё нет

Пишите «проверка запрошена», если есть только запрос; «проверено» — когда имеется подходящий результат проверки. Отдельно укажите, что рассчитали или оценили, что наблюдали сами и чего пока не знаете.

Не обозначайте важный статус проверки только цветом. Добавьте слова, например «Проверено» или «Ещё не проверено», либо другой понятный видимый признак. [WCAG 2.2, критерий 1.4.1 Use of Color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color) формулирует этот принцип для веб-контента. В данном чек-листе это ориентир для редакционного дизайна, а не заявление о соответствии готового материала стандарту.

Наконец, различайте число подготовленных материалов, число прошедших проверку и наблюдение за тем, чему научился человек. Одно измерение не заменяет другое.

**Дополнительный вымышленный пример для веб-страницы.** В 10:00 и в 11:00 проверяющий получил по одному адресу точно одинаковое содержимое страницы. Это два наблюдения содержания в указанное время, а не доказательство одного и того же развёртывания: разные выпуски могут отдавать одинаковые байты. Запишите адрес, время наблюдения и точную проверенную редакцию/отпечаток содержимого; идентификатор неизменяемого развёртывания и состав пакета связывайте отдельно, если они действительно проверены. Если известен только текст или снимок экрана, так и назовите объём проверки. Без записи о развёртывании не объявляйте текущий выпуск установленным по совпадению содержимого. Пример не описывает состояние реального сайта.

**Отчёт найден — тезис ещё не проверен.** В вымышленном отчёте написано «50 запросов в сутки». Точная копия отчёта подтверждает, что автор так написал, но не действующий лимит. В карточке разделяйте утверждение и редакцию отчёта, адрес и дату чтения первичного источника, точные условия (модель, тариф, период) и вердикт. Если официальная страница в той же области подтверждает 50 — тезис подтверждён на дату чтения; если показывает 20 — текущий тезис противоречит источнику, а старое утверждение сохраняется как историческое; если источник недоступен или область не сопоставима — UNKNOWN. Не называйте неподтверждённое утверждение ложью и не переносите старую цифру в новую языковую версию как действующий факт. [NIST AI 600-1, §2.2](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) описывает риск убедительных, но ошибочных ответов и цитат генеративного ИИ. Это редакционный контроль, а не проверка настоящего тарифа или разрешение на публикацию.

## Перед выпуском

- У обеих версий одна исходная редакция и проверяемый фрагмент.
- Все существенные условия, числа, единицы и ограничения сохранены.
- Если источник изменился, заново сверьте оба текста с новой редакцией. Для каждого языка отметьте «Смысл сохранён», «Нужна правка» или «Не проверено».
- Понятно, что только запрошено, а что подтверждено результатом проверки.
- Всё неизвестное отмечено как неизвестное.
- Права на материалы и фактический вид готового текста проверяются отдельно.

Чек-лист помогает организовать проверку. Он не гарантирует отсутствие ошибок, доступность готового ролика или результаты обучения.

---

# One claim, two languages: a short editorial checklist

How to preserve a source's meaning when making a short text, card or caption in Russian and English.

## 1. Start with one exact edition

Record the original statement or rule, source title, date or version, section and exact words you rely on. If the document changes, check that passage again. Do not replace the earlier source with a similar text solely because their titles match.

Sections 5.2.1 and 5.2.2 of [W3C PROV-DM (2013)](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-derivation) distinguish derivation relationships and revisions. This helps record where new wording came from and how it changed. But that record alone does not show that the original statement is true.

## 2. Compare meaning, not translation length

Check five elements in each language:

- who does what;
- under which condition;
- permission, obligation or prohibition;
- quantity and unit;
- who or what the rule applies to: have words like “only,” “all” or “not” been preserved?

**Fictional example:** a workshop rule says, “During the session, you may attach one paper clip only to a sheet without writing.”

A meaning-preserving Russian version: «Во время занятия можно прикрепить одну бумажную скрепку только к листу без надписей».

“Attach a paper clip to any sheet” changes permission to an instruction and removes the restriction. Being shorter does not make it equivalent.

**Percentages.** Keep the denominator, unit, period and status (target or observation). In a fictional report, 99 successful requests out of 100 = 99%: one request failed, not necessarily one minute of downtime. Another fictional inventory records exactly 99 of 100 minutes meeting a predefined criterion: one minute did not. Identical percentages do not make these measures interchangeable. A 0/0 ratio is undefined. Reject translating “99% successful requests” as “99% uptime”; if the denominator or period is missing, record UNKNOWN and request the exact definition. Neither an observation nor a target establishes deployment, current state or action authority. See event- and time-based indicators in [Google SRE Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/#what_to_measure_using_slis).

## 3. Recheck both versions after a source revision

If “sheet without writing” becomes “unused sheet” in a revised source, reread both language versions and compare them with that edition. The two expressions may describe different sheets. Do not carry the earlier check over automatically: first compare the new wording and conditions.

If only formatting changed, wording can remain after confirming that the substantive conditions are unchanged. If the meaning and source edition match, it is one claim in two languages, even with different titles.

## 4. Say what has been checked and what has not

Write “check requested” when there is only a request, and “checked” when the corresponding check result exists. Separately note what you calculated or estimated, what you observed directly, and what you still do not know.

Do not show an important check status by color alone. Add words such as “Checked” or “Not checked yet”, or another meaningful visible cue. [WCAG 2.2, Success Criterion 1.4.1 Use of Color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color) states this principle for web content. It is a design reference here, not a claim that a finished item conforms to the standard.

Finally, distinguish the number of materials prepared, the number that passed review, and observations of what someone learned. One measure does not substitute for another.

**Optional fictional webpage example.** At 10:00 and 11:00 a reviewer receives exactly identical page content at the same address. These are two observations of content at those times, not proof of the same deployment: distinct releases can serve identical bytes. Record the address, observation time and exact checked content edition/digest; bind the immutable deployment ID and package contents separately when actually verified. If only text or a screenshot was observed, label that narrower scope. Without deployment evidence, do not declare the current release established from matching content. This example describes no actual website state.

**Report found does not mean claim verified.** A fictional report states “50 requests per day.” An exact copy establishes what the author wrote, not the current limit. Record the assertion and report edition separately from the primary-source address, observation date, exact conditions (model, tier, period) and verdict. If an official page in the same scope confirms 50, the claim is supported as of the observation; if it shows 20, the current claim conflicts with the source and the earlier statement remains historical; if the source is inaccessible or the scopes are incomparable, mark UNKNOWN. Do not label an unverified claim false or carry an old figure into a new language version as a current fact. [NIST AI 600-1, §2.2](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) describes the risk of plausible but erroneous generative-AI answers and citations. This is an editorial check, not verification of a real tariff or release authority.

## Before release

- Both versions point to one exact source edition and checkable passage.
- Essential conditions, quantities, units and restrictions remain intact.
- If the source has changed, check both texts against the new edition. For each language, select “Meaning preserved”, “Needs revision” or “Not checked”.
- It is clear what was only requested and what a check result confirms.
- Unknown information stays marked as unknown.
- Rights and the actual appearance of the final text are checked separately.

This checklist organizes editorial review. It does not guarantee an error-free result, finished-video accessibility or learning outcomes.
