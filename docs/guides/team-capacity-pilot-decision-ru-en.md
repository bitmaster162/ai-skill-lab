# Решение по пилоту / Pilot decision

**RU.** Сколько минут высвободилось с учётом проверок, исправлений и настройки? До пилота зафиксируйте один процесс, период, объём, сложность работ, правила приёмки и допустимую долю работ с ошибками `q`. Берите сводные замеры за весь период. Не исключайте неудачные попытки.

**EN.** How many minutes did the team free up after review, rework and setup? Before the pilot, fix one workflow, period, workload, task mix, acceptance rules and maximum share of items requiring correction `q`. Use aggregate measurements over the entire period. Include failed attempts.

## Что измерять / What to measure

| Поле / Field | Правило / Rule | Замер или диапазон / Value or range |
|---|---|---|
| G | Из полного времени прежнего процесса вычтите время пилота без проверок, исправлений и настройки. Сравнивайте одинаковый объём при одинаковом качестве. / All baseline minutes minus pilot minutes excluding the three costs below. Match output and quality. | ______ |
| R, m | Число проверок команды с повторами и среднее число минут на проверку. / All team review events including repeats, and mean minutes per event. | ______ |
| N, K, p | Из N уникальных работ K потребовали исправлений. Каждую считать один раз. / Of N distinct items, K needed correction. Count each item once. `p = K / N` | ______ |
| c | Минуты всех исправлений без проверок, делённые на K. При подтверждённом K = 0 затраты на исправления равны нулю. / Total correction minutes excluding reviews, divided by K. Confirmed K = 0 means zero rework. | ______ |
| S | Минуты настройки один раз за весь период. / Setup minutes once across the full period. | ______ |

`N, R, K` — целые числа / whole counts · `N > 0` · `0 ≤ K ≤ N` · `0 ≤ q ≤ 1` · `R, m, c, S ≥ 0`

**RU.** Сверьте журнал по формуле `D = G − R × m − K × c − S`. Каждую минуту учитывайте один раз. Для фактического решения нужны замеры. Доля из калькулятора даёт только сценарий.

**EN.** Reconcile the log using `D = G − R × m − K × c − S`. Count each minute once. A real decision requires measurements. The calculator's assumed share produces a scenario only.

## Когда выигрыш равен нулю / Time break-even

`D = 0` · При изменении одного параметра остальные фиксированы. / Vary one input at a time, holding the others fixed.

| Меняется / Vary | Порог равенства / Break-even value |
|---|---|
| Проверки / Reviews | `R* = (G − N × p × c − S) / m` |
| Минуты на проверку / Minutes per review | `m* = (G − N × p × c − S) / R` |
| Доля с ошибками / Defect rate | `p* = (G − R × m − S) / (N × c)` |
| Настройка / Setup | `S* = G − R × m − N × p × c` |

**RU.** Для выигрыша параметр должен быть строго ниже своего порога. Сравнивайте без округления. При положительном пороге для целого R максимум равен `ceil(R*) − 1`. При нулевом делителе используйте D напрямую. Не сокращайте обязательные проверки.

**EN.** A time gain requires a value strictly below its threshold. Compare before rounding. For a positive threshold the largest whole review count is `ceil(R*) − 1`. For a zero divisor, use D directly. Keep every required check.

## Как принять решение / How to decide

**RU.** Если замеры заданы диапазонами, для нижней границы L берите минимум G и максимумы затрат, для верхней U — наоборот. Это консервативные границы при фиксированном N. Укажите основание каждого диапазона. Для точных замеров L = U = D.

**EN.** For measured ranges, use the lowest G and highest costs for the lower bound L. Reverse the choices for the upper bound U. These are conservative bounds at fixed N. Document each range. For exact measurements L = U = D.

`L = G_min − R_max × m_max − K_max × c_max − S_max`

`U = G_max − R_min × m_min − K_min × c_min − S_min`

| Первое подходящее условие / First matching rule | Решение / Decision |
|---|---|
| Подтверждены критическая ошибка, пропуск обязательной проверки, провал приёмки или превышение лимита `p_min > q`. / Confirmed critical error, skipped mandatory review, failed acceptance or `p_min > q`. | **STOP** · Остановить вариант и устранить причину. / Stop this variant and address the cause. |
| Нет обязательного замера, сопоставимой базы, подтверждения качества или q. Данные противоречивы, N = 0 или есть лишь предположение. / Missing measurement, comparable baseline, quality evidence or q. Inconsistent inputs, N = 0 or estimates only. | **HOLD** · Уточнить данные. / Resolve the evidence gap. |
| `U < 0` | **STOP** · Даже лучший результат отрицателен. / Even the best case loses time. |
| `L > 0` и / and `p_max ≤ q` | **GO** · Передать владельцу решение о продолжении в тех же границах. / Refer continuation in the same scope to the owner. |
| Остальное, включая D = 0 или неопределённость по лимиту. / Otherwise, including D = 0 or uncertainty across the quality limit. | **HOLD** · Не расширять, уточнить спорный замер. / Do not expand. Refine the uncertain measurement. |

**RU.** Фиксируйте только вывод за выбранный период. GO не даёт разрешения на запуск.

**EN.** Record the finding for the selected period only. GO grants no launch authority.

Процесс / Workflow ____ · Период / Period ____ · Источник и дата / Source and date ____ · q ____ · Качество / Quality ____ · [L, U] ____ · Решение и основание / Decision and reason ____ · Владелец / Owner ____

## 24 учебных случая / 24 synthetic cases

**RU.** Вымышленный журнал за два месяца. Для упражнения 2 × 2 340 минут из рабочего листа приняты как G. В примере все замеры и приёмка подтверждены, кроме отмеченных исключений. Для каждой работы нужна проверка, для каждой исправленной — ещё хотя бы одна. Лимит 5% выбран только для упражнения.

**EN.** Fictional two-month log. Use twice the worksheet’s 2,340 minutes as G for this exercise. Assume complete measurements and acceptance unless flagged. Every item requires a review and every corrected item at least one recheck. The 5% limit applies only to this exercise.

`G = 4,680 min · N = 800 · R = 888 · m = 5 min · K = 20 · p = 2.5% · c = 6 min · S = 120 min · q = 5%`

`D = 4,680 − 888 × 5 − 20 × 6 − 120 = 0 min`

`R* = 888 · m* = 5 min · p* = 2.5% · S* = 120 min`

**RU.** Меняйте только указанные поля. В строках с двумя номерами значения даны попарно. «?» означает, что данных нет.

**EN.** Change only the listed fields. In paired rows, read the values in order. “?” means missing evidence.

| № | Изменение / Change | Баланс по журналу, мин / Logged balance, min | Решение / Decision |
|---|---|---:|---|
| 01 | Исходные данные / As above | 0 | HOLD |
| 02, 03 | R = 887 / 889 | +5 / −5 | GO / STOP |
| 04, 05 | m = 4.99 / 5.01 | +8.88 / −8.88 | GO / STOP |
| 06, 07 | K = 19 / 21 (2.375% / 2.625%) | +6 / −6 | GO / STOP |
| 08, 09 | S = 119 / 121 | +1 / −1 | GO / STOP |
| 10, 11 | R = 860, K = 40 / 41 (5% / 5.125%) | +20 / +14 | GO / STOP |
| 12 | R = 860, K ∈ [40, 41] | [+14, +20] | HOLD |
| 13 | R ∈ [887, 889] | [−5, +5] | HOLD |
| 14 | R ∈ [886, 887], m ∈ [4.99, 5] | [+5, +18.86] | GO |
| 15 | R ∈ [889, 890] | [−10, −5] | STOP |
| 16 | R = 887, G ∈ [4675, 4685] | [0, +10] | HOLD |
| 17, 18 | S = ? / K = ? | ? / ? | HOLD / HOLD |
| 19 | K = 0, c не требуется / c unnecessary | +120 | GO |
| 20 | R = 887, G только из калькулятора / calculator estimate only | ? | HOLD |
| 21 | R = 887, критическая ошибка / critical error | +5 | STOP |
| 22 | R = 887, нет подтверждения качества / quality unverified | +5 | HOLD |
| 23 | N = 0 | ? | HOLD |
| 24 | R = 819, пропущена обязательная проверка / required check skipped | +345 | STOP |

**RU.** В № 11 журнал показывает выигрыш 14 минут, но доля работ с ошибками превышает лимит. В № 24 требуется минимум 800 + 20 = 820 проверок. Зачесть 345 минут нельзя.

**EN.** In case 11, the recorded 14 minutes cannot override a quality breach. In case 24, at least 800 + 20 = 820 reviews are required. The apparent 345 minutes cannot be credited.

[Исходные данные / Inputs](https://github.com/bitmaster162/ai-skill-lab/blob/456661de8a0555a0be2a40708ec77cb1efa66d07/docs/guides/team-capacity-worksheet-ru-en.md#L9-L37) · [Порог в рабочем листе / Worksheet threshold](https://github.com/bitmaster162/ai-skill-lab/blob/456661de8a0555a0be2a40708ec77cb1efa66d07/docs/guides/team-capacity-worksheet-ru-en.md#L83-L93) · [Калькулятор / Calculator](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/BusinessValueCalculator.tsx#L53-L79)
