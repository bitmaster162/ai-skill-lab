# Работы и повторные исправления / Items and repeat corrections

**RU.** Команда готовит черновики ответов по рабочим заметкам. За два месяца она проверила новый способ работы. Сколько времени осталось после проверок, исправлений и настройки? Можно ли рекомендовать продолжение пилота? Все данные вымышлены.

**EN.** A team drafts replies from work notes. It tried a new workflow for two months. How much time did the team free up after review, rework and setup? Would you recommend continuing the pilot? All data are fictional.

## Лист участника / Learner worksheet

### Условия / Given

| Показатель / Measure | За два месяца / Two-month total or rate |
|---|---:|
| Уникальные работы / Distinct items (N) | 800 |
| Выигрыш до проверок, исправлений и настройки / Gross minutes saved before review, rework and setup (G) | 4680 min |
| Все проверки команды, включая повторные / Team reviews including rechecks (R) | 860 |
| Среднее время одной проверки / Mean time per review (m) | 5 min |
| Настройка один раз за период / One-time setup (S) | 120 min |
| Максимальная доля работ, потребовавших исправлений / Maximum share of items needing correction (q) | 5% |

**RU.** Объём, сложность и правила приёмки одинаковы для обоих способов работы. Каждую работу нужно проверить, каждую исправленную работу — повторно проверить хотя бы один раз. Лимит 5% включительно выбран только для этого упражнения.

**EN.** Both workflows have the same volume, task mix and acceptance rules. Every item needs a review. Each corrected item needs at least one recheck. The 5% limit is inclusive and applies only to this exercise.

### Как считать / How to calculate

| Величина / Quantity | Правило / Rule |
|---|---|
| E | Число отдельных исправлений, включая повторные. / Count every correction event, including repeats. |
| K | Число уникальных работ, которым потребовалось исправление. Считайте каждый ID один раз. / Count distinct items that needed correction. Count each item ID once. |
| p = K / N | Доля затронутых работ. Для записи в процентах умножьте на 100. / Share of affected items. Multiply by 100 to report a percentage. |
| T = Σ tᵢ, i = 1 … E | Сложите минуты всех E исправлений без проверок. / Add the minutes of all E correction events, excluding reviews. |
| D = G − R × m − T − S | Баланс времени в минутах. / Net time saved in minutes. |

**RU.** Сохраняйте неудачные попытки. Каждую минуту вычитайте один раз. Повторные проверки уже входят в R. Сравнивайте до округления. Неизвестное значение обозначьте знаком «?».

**EN.** Include failed attempts. Deduct each minute once. R already includes rechecks. Compare before rounding. Mark an unknown value with “?”.

### Как выбрать решение / How to decide

**RU.** В этих задачах время измерено точно. Примените первое подходящее правило сверху вниз.

**EN.** These exercises use exact times. Apply the first matching rule from the top.

| № | Условие / Condition | Решение / Decision |
|---|---|---|
| 1 | Подтверждены критическая ошибка, пропуск обязательной проверки, провал приёмки или превышение лимита (p > q). / A critical error, missed mandatory review, failed acceptance or breach of the limit (p > q) is confirmed. | STOP |
| 2 | Неизвестна доля p либо нет обязательного замера, сопоставимой базы, лимита или подтверждения качества и полноты проверок. Это правило действует и при противоречивых данных, N = 0 или одних предположениях. / The share p is unknown, or a required measurement, comparable baseline, limit or proof of quality and review coverage is missing. This rule also applies if the data conflict, N = 0 or only estimates are available. | HOLD |
| 3 | D < 0. Команда затратила дополнительное время. / D < 0. The team spent extra time. | STOP |
| 4 | D > 0 и p ≤ q. / D > 0 and p ≤ q. | GO |
| 5 | Остальные случаи, включая D = 0. / All other cases, including D = 0. | HOLD |

**RU.** STOP — остановить этот вариант и устранить причину. HOLD — отложить решение и уточнить данные. GO — предложить владельцу процесса продолжение в тех же границах. Разрешение на запуск остаётся отдельным решением.

**EN.** STOP means stop this variant and address the cause. HOLD means defer the decision and resolve the uncertainty. GO means recommend continuation in the same scope to the process owner. A launch requires separate authorization.

### 1. Первое решение без ID / First decision without item IDs

**RU.** В журнале 41 отдельное исправление по 6 минут. Коды работ скрыты. Все остальные замеры подтверждены, приёмка пройдена, обязательные проверки подтверждены отдельным журналом. Критических ошибок нет. Запишите решение до раскрытия кодов.

**EN.** The log contains 41 separate corrections of 6 minutes each. Item IDs are hidden. All other measurements are confirmed, acceptance passed and a separate log confirms every mandatory review. There are no critical errors. Record your decision before revealing the IDs.

| K | p (%) | T (min) | D (min) | Решение / Decision | Какое свидетельство нужно? / What evidence do you need? |
|---|---|---|---|---|---|
| `______` | `______` | `______` | `______` | `______` | `____________________` |

<details>
<summary><strong>2. Откройте после первого ответа. Распределение по ID и пять задач / Open after your first answer. Item IDs and five exercises</strong></summary>

**RU.** В журнале A раскрыты коды из первого задания. Журнал B показывает альтернативное распределение такого же числа исправлений. Все коды учебные.

**EN.** Log A reveals the IDs from the opening exercise. Log B shows a different way to distribute the same number of corrections. All IDs are fictional.

| Журнал / Log | Исправления по ID / Corrections by item ID | Без исправлений / No corrections |
|---|---|---|
| A | У работ 001–039 по одному исправлению. У работы 040 два. / Items 001–039 have one correction each. Item 040 has two. | 041–800 (760) |
| B | У работ 001–041 по одному исправлению. / Items 001–041 have one correction each. | 042–800 (759) |

**RU.** Пересмотрите первое решение с учётом журнала A. Запишите, какая величина изменилась или стала известна и почему.

**EN.** Revisit your first decision using Log A. Record which quantity changed or became known and why.

**После раскрытия / After the reveal**   K `______`   p (%) `______`   T (min) `______`   D (min) `______`   Решение / Decision `______`

**Основание / Reason** `____________________________________________________`

### 3. Пять независимых вариантов / Five independent scenarios

**RU.** Каждый вариант охватывает те же два месяца. Не складывайте строки. Сохраняйте исходные условия и все подтверждения качества. Меняются только коды затронутых работ и длительности правок. В журнале A последние две длительности относятся к работе 040.

**EN.** Each row covers the same two months. Evaluate it independently. Keep the original inputs and all quality evidence fixed. Only the affected IDs and correction times vary. In Log A the final two durations both belong to item 040.

| № | Журнал / Log | Минуты исправлений / Correction minutes | K | p (%) | T (min) | D (min) | Решение и причина / Decision and reason |
|---|---|---|---|---|---|---|---|
| 1 | A | 39 × 6 + 2 + 4 | `____` | `____` | `____` | `____` | `______________` |
| 2 | A | 39 × 6 + 6 + 6 | `____` | `____` | `____` | `____` | `______________` |
| 3 | A | 39 × 6 + 13 + 13 | `____` | `____` | `____` | `____` | `______________` |
| 4 | A | 39 × 6 + 13 + 14 | `____` | `____` | `____` | `____` | `______________` |
| 5 | B | 41 × 6 | `____` | `____` | `____` | `____` | `______________` |

**RU.** Сопоставьте варианты 2 и 5. Что можно установить по общему числу проверок, а что требует сверки по каждой работе?

**EN.** Compare scenarios 2 and 5. What can the review count establish, and what requires item-level evidence?

**Ответ / Response** `_______________________________________________________`

</details>

---

<details>
<summary><strong>Ключ ведущего. Открыть после пяти задач / Facilitator key. Open after all five exercises</strong></summary>

### До и после раскрытия / Before and after the reveal

**RU.** Проверки заняли 860 × 5 = 4 300 минут. После вычета времени на разовую настройку остаётся 4 680 − 4 300 − 120 = 260 минут до учёта исправлений. Во всех вариантах D = 260 − T.

**EN.** Reviews took 860 × 5 = 4,300 minutes. Deduct setup once to get 4,680 − 4,300 − 120 = 260 minutes before rework. In every scenario D = 260 − T.

| Этап / Stage | K | p | T (min) | D (min) | Решение / Decision |
|---|---:|---:|---:|---:|---|
| ID скрыты / IDs hidden | ? | ? | 41 × 6 = 246 | 260 − 246 = +14 | HOLD |
| Раскрыт журнал A / Log A revealed | 39 + 1 = 40 | 40 / 800 = 5% | 246 | +14 | GO |

**RU.** До раскрытия известна длительность правок, но один и тот же объект мог встречаться несколько раз. Нужна связь каждой правки с кодом работы или проверенная сводка по уникальным кодам. Сверка даёт 760 + 39 + 1 = 800 работ. На 40 работ приходится 39 + 2 = 41 исправление. Время обеих правок работы 040 входит в T. При подтверждённом качестве и приёмке ровно 5% допустимо.

**EN.** The correction time was known from the start, but an item could occur more than once. The missing evidence is a link from each correction to its item or a verified count of distinct affected IDs. After the reveal, 760 + 39 + 1 = 800 items. The 40 affected items account for 39 + 2 = 41 corrections. Both corrections to item 040 still count toward rework time. With quality and acceptance confirmed, exactly 5% is allowed.

### Решения по пяти вариантам / Five worked decisions

| № | K | p = K / 800 | T (min) | D (min) | Решение / Decision | Основание / Reason |
|---|---:|---:|---|---|---|---|
| 1 | 40 | 5% | 234 + 2 + 4 = 240 | 260 − 240 = +20 | GO | Выигрыш при допустимой доле. / A gain within the limit. |
| 2 | 40 | 5% | 234 + 6 + 6 = 246 | 260 − 246 = +14 | GO | Обе правки одной работы учтены. / Both corrections to one item count. |
| 3 | 40 | 5% | 234 + 13 + 13 = 260 | 260 − 260 = 0 | HOLD | Дополнительного времени нет. / No time was freed. |
| 4 | 40 | 5% | 234 + 13 + 14 = 261 | 260 − 261 = −1 | STOP | Потеря одной минуты. / One minute lost. |
| 5 | 41 | 5.125% | 41 × 6 = 246 | 260 − 246 = +14 | STOP | Превышен лимит качества. / The quality limit was exceeded. |

### Обсуждение / Debrief

**RU.** В вариантах 2 и 5 зарегистрировано 41 исправление, на правки ушло 246 минут, а выигрыш составил 14 минут. В варианте 2 затронуто 40 работ, в варианте 5 — 41. При лимите 5% исправления допустимы максимум в 40 работах (800 × 5% = 40). Доля 41 / 800 = 5,125% превышает 5%. Округление до целого процента скрыло бы превышение.

**EN.** Scenarios 2 and 5 share the same 41 events, 246 rework minutes and 14 minutes saved. Scenario 2 affects 40 items. Scenario 5 affects 41 distinct items. The limit is 800 × 5% = 40 items. The rate of 41 / 800 = 5.125% exceeds it. Rounding to a whole percent would hide the breach.

**RU.** В варианте 2 среднее время на исправление равно 246 / 41 = 6 минут, а на затронутую работу — 246 / 40 = 6,15 минуты. При K > 0 среднее на затронутую работу c = T / K. В балансе вычитайте T или K × c один раз. При подтверждённом отсутствии исправлений T = 0, среднее c не требуется.

**EN.** In scenario 2, mean time per correction is 246 / 41 = 6 minutes. Mean time per affected item is 246 / 40 = 6.15 minutes. For K > 0, the mean per affected item is c = T / K. Deduct the same cost once, using either T or K × c. When zero corrections are confirmed, T = 0 and no mean is needed.

**RU.** При соблюдении требований качества команда высвобождает время, только если T < 260. Равенство T = 260 даёт D = 0. Команда потратила весь выигрыш, поэтому основания рекомендовать продолжение по времени нет. При T > 260 команда теряет время. Эти границы относятся к данному примеру.

**EN.** Once quality requirements are met, a gain requires T < 260. At T = 260, D = 0. All the time saved was consumed, so there is no time gain to support continuation. At T > 260 the team loses time. These thresholds apply to this exercise.

**RU.** Для журнала A нужно как минимум 800 + 40 = 840 проверок, для B — 800 + 41 = 841. В обоих случаях 860 проверок достаточно по количеству. Чтобы подтвердить каждую обязательную проверку, сверьте по ID исходную проверку и повторную после исправления. Когда подтвердить полноту проверок невозможно и иных причин для остановки нет, решение — HOLD. Доказанный пропуск требует STOP даже при положительном балансе.

**EN.** Log A requires at least 800 + 40 = 840 reviews. Log B requires 800 + 41 = 841. The total of 860 meets both minima. To establish coverage, match each ID to its initial review and, where applicable, a review after correction. Missing evidence calls for HOLD unless a separate stop condition is confirmed. A confirmed missed review requires STOP even with a time gain.

</details>

## Источники для ведущего / Facilitator references

**RU.** За основу взяты варианты с 860 проверками за два месяца. Валовой выигрыш рассчитан по учебному допущению G = 2 × 39 × 60 = 4 680 минут. Распределение по кодам и длительности отдельных правок придуманы для этого задания. В реальном пилоте нужны замеры за сопоставимый период.

**EN.** The exercise uses the variants with 860 reviews over two months. The assumed gross gain is G = 2 × 39 × 60 = 4,680 minutes. Item IDs and individual correction times were created for this exercise. A real pilot requires measurements over a comparable period.

- [Единицы учёта и формула / Counting units and formula](https://github.com/bitmaster162/ai-skill-lab/blob/68bf419d4250dc984b4c35357229ca10120a15b3/docs/guides/team-capacity-pilot-decision-ru-en.md#L11-L21)
- [Порядок решений и работа с диапазонами / Decision order and measured ranges](https://github.com/bitmaster162/ai-skill-lab/blob/68bf419d4250dc984b4c35357229ca10120a15b3/docs/guides/team-capacity-pilot-decision-ru-en.md#L38-L58)
- [Условия упражнения и варианты с 860 проверками / Exercise assumptions and variants with 860 reviews](https://github.com/bitmaster162/ai-skill-lab/blob/68bf419d4250dc984b4c35357229ca10120a15b3/docs/guides/team-capacity-pilot-decision-ru-en.md#L64-L86)
- [Раздельный учёт времени / Separating review and rework time](https://github.com/bitmaster162/ai-skill-lab/blob/456661de8a0555a0be2a40708ec77cb1efa66d07/docs/guides/team-capacity-worksheet-ru-en.md#L9-L10)
- [Месячные исходные данные / Monthly inputs](https://github.com/bitmaster162/ai-skill-lab/blob/456661de8a0555a0be2a40708ec77cb1efa66d07/docs/guides/team-capacity-worksheet-ru-en.md#L24-L37)
- [Порог равенства и округление / Break-even and rounding](https://github.com/bitmaster162/ai-skill-lab/blob/456661de8a0555a0be2a40708ec77cb1efa66d07/docs/guides/team-capacity-worksheet-ru-en.md#L83-L93)
