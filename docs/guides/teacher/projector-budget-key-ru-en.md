# Как уложиться в лимит памяти? / Will it fit the memory budget?

## Только преподавателю / Instructor only

Выдавайте только ученический файл. Ключ в открытом репозитории доступен другим читателям. При преждевременном раскрытии ключа самостоятельный итог не устанавливается.

Share only the learner file. A key in a public repository is accessible to other readers. Early disclosure prevents an independent overall assessment.

Источник / Source — [Latent Cache Flow, v2, §4.1.4, Table 2](https://arxiv.org/html/2605.22863v2).

Size относится только к bf16-проектору. Wtd Avg — взвешенная точность по MMLU-R, ARC-C, OBQA и MMLU-Pro.

Size covers the bf16 projector alone. Wtd Avg is weighted accuracy across MMLU-R, ARC-C, OBQA and MMLU-Pro.

Пороги и буфер условные. В обоих языках используется десятичная точка.

The thresholds and buffer are fictional. Both languages use a decimal point.

## 1. Проверка ограничений / Checking constraints

**Size ≤ 30 MB · Wtd Avg ≥ 31.93%**

| Конфигурация / Config | Size (MB) | Wtd Avg (%) | Размер / Size | Точность / Accuracy |
|---|---:|---:|---|---|
| C2C (reference) | 956 | 29.13 | Нет / No | Нет / No |
| LCF-128 full (28L) | 39 | 31.94 | Нет / No | Да / Yes |
| LCF-128 pruned (19L) | 26 | 31.92 | Да / Yes | Нет / No |
| LCF-128 critical (9L) | 13 | 31.26 | Да / Yes | Нет / No |
| LCF-128 critical (6L) | 8 | 29.41 | Да / Yes | Нет / No |

**1.1.** Ограничению размера удовлетворяют 19L, 9L и 6L. / The size limit admits 19L, 9L and 6L.

**1.2.** Порог точности проходит только 28L. / Only 28L meets the accuracy threshold.

**1.3.** Пересечение пусто. Ни одна из пяти строк не удовлетворяет обоим условиям.

The intersection is empty. None of the five rows satisfies both conditions.

**1.4.** Разность для 19L / Difference for 19L:

`31.92 − 31.93 = −0.01 pp`

Округление обоих значений до 31.9 создаёт ложное равенство и ошибочно допускает 19L. Сравнение выполняется по исходным напечатанным значениям.

Rounding both values to 31.9 creates a false equality and incorrectly admits 19L. Use the original displayed values for comparison.

### Оценивание / Scoring — 4 балла / points

- 1.1 — 1 за все пять проверок размера. / 1 for all five size checks.
- 1.2 — 1 за все пять проверок точности. / 1 for all five accuracy checks.
- 1.3 — 1 за правильное пересечение. / 1 for the correct intersection.
- 1.4 — 1 за точную разность и объяснение ошибки округления. / 1 for the exact difference and explanation of the rounding error.

## 2. Изменение одного условия / Changing one constraint

### Сохранить точность / Keep the accuracy threshold

**2.1.** LCF-128 full (28L).

- Минимальный бюджет / Minimum budget — **39 MB**.
- Изменение / Change — `39 − 30 = +9 MB`.

**2.2.** Только 28L достигает 31.93%. Этот вариант требует 39 MB. При бюджете ровно 39 MB условие размера выполняется по равенству. Любой меньший бюджет исключает единственную подходящую строку.

Only 28L reaches 31.93%. It requires 39 MB. A budget of exactly 39 MB satisfies the inclusive size limit. Any smaller budget excludes the only qualifying row.

### Сохранить бюджет / Keep the budget

**2.3.** LCF-128 pruned (19L).

- Наивысший достижимый порог / Highest achievable threshold — **31.92%**.
- Изменение / Change — `31.92 − 31.93 = −0.01 pp`.

**2.4.** При бюджете 30 MB остаются три значения точности.

Three accuracy values remain within the 30 MB budget.

`max(31.92, 31.26, 29.41) = 31.92`

19L удовлетворяет новому порогу по равенству. Более высокий порог исключает все три доступные конфигурации.

19L meets the revised threshold exactly. A higher threshold excludes all three eligible configurations.

### Независимая проверка / Independent check

| Изменено / Changed | Size | Wtd Avg |
|---|---|---|
| Только бюджет / Budget only | 39 ≤ 39 | 31.94 ≥ 31.93 |
| Только порог / Threshold only | 26 ≤ 30 | 31.92 ≥ 31.92 |

Оба решения допустимы в пределах пяти строк. Величины 9 MB и 0.01 п.п. имеют разные единицы. Для выбора между ними требуется дополнительный приоритет.

Both solutions are feasible among the five rows. The adjustments of 9 MB and 0.01 pp have different units. Choosing between them requires an additional priority.

### Оценивание / Scoring — 4 балла / points

- 2.1 — 1 за конфигурацию, бюджет и изменение в MB. / 1 for the configuration, budget and change in MB.
- 2.2 — 1 за обоснование минимальности бюджета. / 1 for establishing the minimum budget.
- 2.3 — 1 за конфигурацию, порог и изменение в п.п. / 1 for the configuration, threshold and change in pp.
- 2.4 — 1 за обоснование максимального достижимого порога. / 1 for establishing the highest achievable threshold.

## 3. Отдельный пример с байтами / A separate byte-count example

Единицы / Units — [NIST, Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html).

Размер вымышленного буфера / Fictional buffer size — **26 500 000 B**.

### 3.1. Лимит / Limit — 26 MB

`26 × 1 000 000 = 26 000 000 B`

`26 000 000 − 26 500 000 = −500 000 B`

Буфер не помещается. / The buffer does not fit.

### 3.2. Лимит / Limit — 26 MiB

`26 × 1 048 576 = 27 262 976 B`

`27 262 976 − 26 500 000 = +762 976 B`

Буфер помещается. / The buffer fits.

### Независимая проверка / Independent check

Разница лимитов должна совпасть с разницей запасов.

The difference between limits must equal the difference between headroom values.

`26 × (1 048 576 − 1 000 000) = 1 262 976 B`

`762 976 − (−500 000) = 1 262 976 B`

### 3.3. Граница применимости / Scope

При включительном ограничении нулевой запас допустим. Размер синтетического буфера нельзя приписывать проектору 19L. Таблица не сообщает точного количества байтов, способа округления размера или точного байтового определения MB для этих измерений.

Zero headroom satisfies an inclusive limit. The synthetic buffer size cannot be attributed to the 19L projector. The table does not establish the exact byte count, size-rounding method or precise byte definition of MB used for these measurements.

### 3.4. Необходимые данные / Required evidence

Для проектора нужны точный размер в байтах и определение учитываемого представления данных. Для всего процесса нужны измерения пиковой памяти при заданной конфигурации и нагрузке с учётом модели, проектора, временных буферов и других выделений памяти.

For the projector, obtain its exact byte count and specify which data representation is included. For the entire process, obtain peak memory measurements under a defined configuration and workload, accounting for the model, projector, temporary buffers and other allocations.

### Оценивание / Scoring — 4 балла / points

- 3.1 — 1 за лимит в байтах, запас и решение для MB. / 1 for the byte limit, headroom and verdict for MB.
- 3.2 — 1 за лимит в байтах, запас и решение для MiB. / 1 for the byte limit, headroom and verdict for MiB.
- 3.3 — 1 за правило равенства и объяснение границы переноса. / 1 for the equality rule and explanation of applicability.
- 3.4 — 1 за различение необходимых данных о проекторе и пике всего процесса. / 1 for distinguishing projector evidence from whole-process peak memory evidence.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Каждый полностью выполненный пункт оценивается в 1 балл. Принимаются равнозначные обоснования с правильными единицами и условиями.

Each fully completed item earns 1 point. Accept equivalent reasoning with correct units and conditions.
