# Как уложиться в лимит памяти? / Will it fit the memory budget?

## Лист ученика / Learner worksheet

**Цель.** Проверить два ограничения и обосновать минимальное изменение одного из них.

**Goal.** Check two constraints and justify the smallest adjustment to one of them.

### Исходные данные / Source data

[Latent Cache Flow, v2, §4.1.4, Table 2](https://arxiv.org/html/2605.22863v2)

- **Size** — размер только bf16-проектора. / Size of the bf16 projector alone.
- **Wtd Avg** — взвешенная точность по MMLU-R, ARC-C, OBQA и MMLU-Pro. / Weighted accuracy across MMLU-R, ARC-C, OBQA and MMLU-Pro.
- **п.п. / pp** — процентные пункты / percentage points.

В частях 1 и 2 используйте только пять приведённых строк и напечатанные значения без промежуточного округления. Таблица не устанавливает точный размер в байтах или способ округления размеров.

For Parts 1 and 2, use only the five listed rows and the displayed values without intermediate rounding. The table does not establish exact byte counts or how sizes were rounded.

Все ограничения и буфер заданы для упражнения. В обоих языках используется десятичная точка.

All constraints and the buffer are defined for this exercise. Both languages use a decimal point.

## 1. Проверка ограничений / Checking constraints

Оба условия должны выполняться одновременно. Граничные значения допускаются.

Both conditions must hold simultaneously. Equality is allowed.

**Size ≤ 30 MB · Wtd Avg ≥ 31.93%**

| Конфигурация / Config | Size (MB) | Wtd Avg (%) | Size ≤ 30 MB | Wtd Avg ≥ 31.93% |
|---|---:|---:|---|---|
| C2C (reference) | 956 | 29.13 | `______` | `______` |
| LCF-128 full (28L) | 39 | 31.94 | `______` | `______` |
| LCF-128 pruned (19L) | 26 | 31.92 | `______` | `______` |
| LCF-128 critical (9L) | 13 | 31.26 | `______` | `______` |
| LCF-128 critical (6L) | 8 | 29.41 | `______` | `______` |

**1.1.** Отметьте выполнение ограничения размера для каждой строки. / Mark whether each row meets the size limit.

**1.2.** Отметьте выполнение порога точности для каждой строки. / Mark whether each row meets the accuracy threshold.

**1.3.** Запишите все конфигурации, удовлетворяющие обоим условиям. / List all configurations satisfying both conditions.

`________________________________________________________`

**1.4.** Можно ли перед сравнением округлить точность и порог до десятых? Обоснуйте ответ и вычислите разность Wtd Avg для 19L минус исходный порог в п.п.

Can you round both accuracy and the threshold to one decimal place before comparing them? Explain and calculate the 19L Wtd Avg minus the original threshold in pp.

`________________________________________________________`

## 2. Изменение одного условия / Changing one constraint

Если совместного решения нет, рассмотрите два независимых варианта. В каждом разрешено изменить только одно условие.

If no configuration meets both constraints, consider two separate alternatives. Change only one constraint in each.

**2.1.** Сохраните исходный порог точности. Найдите минимальный бюджет, укажите конфигурацию и изменение бюджета в MB.

Keep the original accuracy threshold. Find the minimum budget, identify the configuration and give the budget change in MB.

`________________________________________________________`

**2.2.** Объясните, почему меньшего бюджета недостаточно. / Explain why a smaller budget would be insufficient.

`________________________________________________________`

**2.3.** Сохраните исходный бюджет. Найдите наивысший достижимый порог точности, укажите конфигурацию и изменение порога в п.п.

Keep the original budget. Find the highest achievable accuracy threshold, identify the configuration and give the threshold change in pp.

`________________________________________________________`

**2.4.** Объясните, почему более высокий порог недостижим при этом бюджете.

Explain why a higher threshold cannot be reached within this budget.

`________________________________________________________`

## 3. Отдельный пример с байтами / A separate byte-count example

Размер вымышленного буфера составляет ровно 26 500 000 B. Этот буфер не представляет какой-либо проектор из публикации.

A fictional buffer occupies exactly 26 500 000 B. It does not represent any projector in the paper.

Единицы для этой части / Units for this part — [NIST, Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html).

- `1 MB = 1 000 000 B`
- `1 MiB = 1 048 576 B`

**Запас / Headroom = лимит / limit − размер / size**

**3.1–3.2.** Для каждого лимита вычислите его величину в байтах, запас и допустимость размещения буфера.

For each limit, calculate its byte count, the headroom and whether the buffer fits.

| Задание / Task | Лимит / Limit | Байты / Bytes | Запас / Headroom (B) | Помещается / Fits |
|---|---|---|---|---|
| 3.1 | 26 MB | `___________` | `___________` | `______` |
| 3.2 | 26 MiB | `___________` | `___________` | `______` |

**3.3.** Допускается ли нулевой запас при включительном ограничении? Можно ли напрямую перенести результат этого примера на проектор 19L? Объясните.

Does zero headroom satisfy an inclusive limit? Can this example's result be applied directly to the 19L projector? Explain.

`________________________________________________________`

**3.4.** Какие данные нужны для проверки размера самого проектора и пиковой памяти всего процесса?

What data would you need to check the projector's size and the peak memory of the entire process?

`________________________________________________________`

`________________________________________________________`

**Конец ученического листа / End of learner worksheet**
