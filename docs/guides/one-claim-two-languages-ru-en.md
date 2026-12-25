# Один тезис — два языка: короткий редакционный чек-лист

Как сохранить смысл источника, когда из него делают короткий текст, карточку или субтитры на русском и английском.

## 1. Начните с одной точной редакции

Запишите исходный тезис, название источника, дату или версию, раздел и нужный фрагмент. Если документ обновился, проверьте этот фрагмент снова. Не заменяйте прежний источник похожим текстом только из-за совпадения названий.

Разделы 5.2.1 и 5.2.2 модели [W3C PROV-DM (2013)](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-derivation) разделяют происхождение производного материала и его редакции. Это полезный принцип для журнала источников, но запись о происхождении сама по себе не подтверждает истинность тезиса.

## 2. Сравните смысл, а не длину перевода

Для каждой языковой версии проверьте пять элементов:

- кто и что делает;
- при каком условии;
- разрешено, обязательно или запрещено;
- количество и единица;
- ограничение области действия: «только», «для всех», «не».

**Вымышленный пример:** правило учебной мастерской — «Во время занятия можно прикрепить одну бумажную скрепку только к листу без надписей».

Исправный английский вариант: “During the session, you may attach one paper clip only to a sheet without writing.”

Вариант “Attach a paper clip to any sheet” меняет разрешение на указание и убирает ограничение. Даже если он короче, это не равнозначная инструкция.

## 3. Обновляйте обе версии после изменения источника

Если в новой редакции «лист без надписей» заменили на «неиспользованный лист», обе версии нужно перечитать и сопоставить с новой редакцией. Эти выражения могут иметь разную область применения. Не переносите автоматически прежний допуск на следующий текст.

Если изменилось только оформление, можно сохранить формулировку после проверки, что существенные условия не изменились. Пара языковых версий относится к одной теме; новый заголовок или язык сам по себе не создаёт нового тезиса.

## 4. Назовите статус и границу результата

Пишите «проверка запрошена», если есть только запрос; «проверено» — когда имеется подходящий результат проверки. Отдельно обозначайте расчётную оценку, прямое наблюдение и недостающие сведения.

Не кодируйте важные статусы только цветом. Добавляйте слова или другие понятные видимые признаки. [WCAG 2.2, критерий 1.4.1 Use of Color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color) формулирует этот принцип для веб-контента. В данном чек-листе это ориентир для редакционного дизайна, а не заявление о соответствии готового материала стандарту.

Наконец, различайте число подготовленных материалов, число прошедших проверку и наблюдение за тем, чему научился человек. Одно измерение не заменяет другое.

**Дополнительный вымышленный пример для веб-страницы.** В 10:00 и в 11:00 проверяющий получил по одному адресу точно одинаковое содержимое страницы. Это два наблюдения содержания в указанное время, а не доказательство одного и того же развёртывания: разные выпуски могут отдавать одинаковые байты. Запишите адрес, время наблюдения и точную проверенную редакцию/отпечаток содержимого; идентификатор неизменяемого развёртывания и состав пакета связывайте отдельно, если они действительно проверены. Если известен только текст или снимок экрана, так и назовите объём проверки. Без записи о развёртывании не объявляйте текущий выпуск установленным по совпадению содержимого. Пример не описывает состояние реального сайта.

**Проверка языковой пары сайта.** Статус HTTP 200 и правильный адрес ещё не подтверждают, что посетитель видит нужную редакцию перевода. Сверьте фактически полученный основной текст обеих страниц по утверждённой редакции и ограничениям тезисов. Отдельно проверьте корректный язык документа для вспомогательных технологий ([WCAG 3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page)) и связи версий `hreflang`: каждая указывает на себя и предусмотренные взаимные альтернативы. Google отмечает, что `hreflang` и HTML `lang` не определяют распознанный язык текста ([Google Search Central](https://developers.google.com/search/docs/specialty/international/localized-versions)). Не выдавайте корректность меток или доступность адреса за проверку содержания перевода, индексации или готовности выпуска.

**Техническая проверка структуры тоже ограничена.** Одного успешного `JSON.parse` недостаточно для проверки JSON-LD языковой пары. В учебном объекте `{"position":1,"position":2}` обычный JavaScript-парсер вернул значение 2, не сообщив о повторе. [RFC 8259, §4](https://www.rfc-editor.org/rfc/rfc8259.html#section-4) рекомендует уникальные имена членов объекта и предупреждает о различиях поведения реализаций при повторах. Для локального строгого контроля проверяйте дубли декодированных имён внутри каждого объекта до свёртки в словарь: например, `"position"` и `"\u0070osition"` — одно имя, а одинаковые имена в двух разных вложенных объектах сами по себе допустимы. Повтор — HOLD для этого контрольного правила. Отдельно сверяйте смысл полей, редакцию источника, локализованные значения и фактически отображённую страницу. Корректный синтаксис не доказывает соответствие схеме, перевод, индексацию, выпуск или право менять сайт.

## Перед выпуском

- У обеих версий одна исходная редакция и проверяемый фрагмент.
- Все существенные условия, числа, единицы и ограничения сохранены.
- Если источник изменился, обе версии перепроверены.
- Статус назван словами, запрос не выдан за результат.
- Всё неизвестное отмечено как неизвестное.
- Права на материалы и фактический вид готового текста проверяются отдельно.

Чек-лист помогает организовать проверку. Он не гарантирует отсутствие ошибок, доступность готового ролика или результаты обучения.

---

# One claim, two languages: a short editorial checklist

How to preserve a source's meaning when making a short text, card or caption in Russian and English.

## 1. Start with one exact edition

Record the source claim, source title, date or version, section and relevant passage. If the document changes, check that passage again. Do not replace the earlier source with a similar text solely because their titles match.

Sections 5.2.1 and 5.2.2 of [W3C PROV-DM (2013)](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-derivation) distinguish derivation relationships and revisions. This is a useful idea for a source log, but recording provenance does not itself establish that a claim is true.

## 2. Compare meaning, not translation length

Check five elements in each language:

- who does what;
- under which condition;
- permission, obligation or prohibition;
- quantity and unit;
- scope restrictions such as “only,” “all” or negation.

**Fictional example:** a workshop rule says, “During the session, you may attach one paper clip only to a sheet without writing.”

A meaning-preserving Russian version: «Во время занятия можно прикрепить одну бумажную скрепку только к листу без надписей».

“Attach a paper clip to any sheet” changes permission to an instruction and removes the restriction. Being shorter does not make it equivalent.

## 3. Recheck both versions after a source revision

If “sheet without writing” becomes “unused sheet” in a revised source, reread both language versions and compare them with that edition. The expressions can have different scopes. Do not automatically carry an earlier approval to new wording.

If only formatting changed, wording can remain after confirming that the substantive conditions are unchanged. Two language versions belong to one content family; a new hook or language does not itself create a new claim.

## 4. Name the status and the boundary of a result

Write “check requested” when there is only a request, and “checked” when the corresponding check result exists. Mark calculated estimates, direct observations and missing information separately.

Do not use color as the sole carrier of important status information. Include wording or another meaningful visible cue. [WCAG 2.2, Success Criterion 1.4.1 Use of Color](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color) states this principle for web content. It is a design reference here, not a claim that a finished item conforms to the standard.

Finally, distinguish the number of materials prepared, the number that passed review, and observations of what someone learned. One measure does not substitute for another.

**Optional fictional webpage example.** At 10:00 and 11:00 a reviewer receives exactly identical page content at the same address. These are two observations of content at those times, not proof of the same deployment: distinct releases can serve identical bytes. Record the address, observation time and exact checked content edition/digest; bind the immutable deployment ID and package contents separately when actually verified. If only text or a screenshot was observed, label that narrower scope. Without deployment evidence, do not declare the current release established from matching content. This example describes no actual website state.

**Check the website language pair.** HTTP 200 and the expected URL do not establish that visitors receive the approved translation revision. Verify the actual main content of both pages against the accepted edition and claim restrictions. Separately check the programmatically declared page language for assistive technologies ([WCAG 3.1.1](https://www.w3.org/TR/WCAG22/#language-of-page)) and the `hreflang` relationships: self-reference and intended reciprocal alternate URLs. Google states that `hreflang` and HTML `lang` do not determine detected page language ([Google Search Central](https://developers.google.com/search/docs/specialty/international/localized-versions)). Correct metadata or URL availability is not evidence of translation content, indexing or release readiness.

**Structural checks have limits too.** A successful `JSON.parse` alone is insufficient to check JSON-LD for a language pair. In the practice object `{"position":1,"position":2}`, ordinary JavaScript parsing returned 2 without reporting the repeat. [RFC 8259, §4](https://www.rfc-editor.org/rfc/rfc8259.html#section-4) recommends unique member names and explains differing implementation behavior when names repeat. For a local strict check, detect duplicates of decoded member names within each object before collapsing pairs into a dictionary: for example, `"position"` and `"\u0070osition"` are the same name, while matching names in different nested objects are not duplicates of one object. A repeat is HOLD under this local acceptance rule. Separately verify field meaning, source edition, localized values and the actual rendered page. Valid syntax does not establish schema compliance, translation quality, indexing, release or authority to change a site.

## Before release

- Both versions point to one exact source edition and checkable passage.
- Essential conditions, quantities, units and restrictions remain intact.
- Both versions have been checked against a revised source.
- Status is explicit in words; a request is not presented as an outcome.
- Unknown information stays marked as unknown.
- Rights and the actual appearance of the final text are checked separately.

This checklist organizes editorial review. It does not guarantee an error-free result, finished-video accessibility or learning outcomes.
