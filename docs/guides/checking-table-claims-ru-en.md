# Можно ли верить подписи к таблице? / Can you trust a table caption?

## Лист ученика / Learner worksheet

Вы редактируете три подписи к опубликованным данным. Каждая спорная подпись придумана для упражнения и не принадлежит авторам публикаций.

You are editing three captions for published data. Each disputed caption was written for this exercise and is not attributed to the researchers.

### Порядок проверки / Review process

1. Уточните версию источника, показатель, единицу измерения и базу сравнения. / Identify the source version, metric, unit and comparison baseline.
2. Проверьте расчёт и условия применимости. / Check the calculation and its scope.
3. Замените подпись проверяемым выводом. / Replace the caption with a verifiable conclusion.

Разность двух процентов выражается в процентных пунктах (п.п.). Для относительного изменения в процентах разность делят на ненулевое исходное значение и умножают на 100.

The difference between two percentages is measured in percentage points (pp). For relative percentage change, divide the difference by the nonzero baseline and multiply by 100.

В обоих языках используется десятичная точка. / Both languages use a decimal point.

## 1. Редакция публикации / Publication version

Table 1 · SigLIP2 → DINOv2 · позиция / position 6

FFM — Final Feature Matching. No — базовый вариант без такой инициализации / baseline without this initialization.

| Версия / Version | Дата / Date | No (%) | FFM (%) |
|---|---|---:|---:|
| [v2](https://arxiv.org/html/2603.12433v2) | 16.03.2026 | 56.7 | 53.8 |
| [v3](https://arxiv.org/html/2603.12433v3) | 02.06.2026 | 50.7 | 53.8 |

**Учебная подпись / Fictional caption**

> В новой редакции точность FFM улучшилась.
>
> FFM accuracy improved in the new version.

**1.** Вычислите FFM − No для каждой версии и объясните знак. / Calculate FFM − No for each version and explain the sign.

| Версия / Version | Разрыв / Margin (pp) | Значение знака / Meaning |
|---|---|---|
| v2 | `______` | `________________________` |
| v3 | `______` | `________________________` |

**2.** Вычислите изменения в порядке v3 − v2. / Calculate the changes using v3 − v2.

| Показатель / Measure | Изменение / Change (pp) |
|---|---|
| FFM | `________` |
| No | `________` |
| Разрыв / Margin (FFM − No) | `________` |

**3.** Оцените утверждение и напишите исправленную подпись с указанием версий. / Evaluate the claim and write a corrected caption identifying the versions.

`________________________________________________________`

**4.** Что можно заключить о причине различий? / What can be concluded about the cause of the differences?

`________________________________________________________`

## 2. Порог и округление / Thresholds and rounding

[Table 8, Appendix A.6.3](https://arxiv.org/html/2510.27413v2) · Orthogonal Procrustes · Llama-IT layer 19 · Gemma Scope 16k

- MRR — среднее обратных рангов правильного признака / mean reciprocal rank of the correct feature.
- MPP — средняя вероятность правильного признака / mean probability assigned to the correct feature.
- k — тысяча / thousand.

| Объём обучающей подвыборки / Training subset size | MRR | MPP |
|---|---:|---:|
| 1k | 0.36 | 0.15 |
| 10k | 0.85 | 0.68 |
| 50k | 0.94 | 0.87 |
| 100k | 0.96 | 0.89 |
| 250k | 0.97 | 0.91 |
| 500k | 0.97 | 0.92 |

Условные пороги упражнения должны выполняться одновременно. / Both exercise thresholds must hold simultaneously.

**MRR ≥ 0.85 и / and MPP ≥ 0.55**

Числа округлены до сотых. Предельная ошибка каждого значения равна 0.005. Рассматривайте только шесть приведённых объёмов.

Values are rounded to two decimal places. The maximum rounding error per value is 0.005. Consider only the six listed sizes.

**Учебная подпись / Fictional caption**

> Минимальный объём, подходящий по напечатанным значениям, гарантированно достаточен.
>
> The smallest size qualifying on the displayed values is guaranteed to be sufficient.

**1.** Найдите минимальный подходящий объём по напечатанным числам. / Find the smallest qualifying size using the displayed values.

`________________________________________________________`

**2.** Найдите минимум, удовлетворяющий обоим порогам при любых совместимых с округлением значениях. Покажите расчёт. / Find the smallest size meeting both thresholds for every value consistent with rounding. Show your calculation.

`________________________________________________________`

`________________________________________________________`

**3.** Оцените утверждение, объясните роль порога и перепишите подпись с границами применимости. / Evaluate the claim, explain the role of the threshold and rewrite the caption with its scope.

`________________________________________________________`

**4.** Возможен ли числовой контрпример? Если да, приведите его. Обоснуйте ответ. Избегайте значений точно посередине между соседними сотыми. / Is a numerical counterexample possible? If so, provide one. Justify your answer. Avoid values exactly halfway between adjacent hundredths.

`________________________________________________________`

## 3. База сравнения / Comparison baseline

[Figure 3, левая часть / left panel](https://arxiv.org/html/2603.18908v3) · MMLU

Стрелка M1 → M2 означает, что представления модели-источника M1 после линейного отображения поступают на выходную голову целевой модели M2.

M1 → M2 means that representations from the source model M1 are linearly mapped and passed to the output head of target model M2.

| M1 | M2 | Native M1 | Native M2 | M1 → M2 | M2 → M1 |
|---|---|---:|---:|---:|---:|
| Gemma3-270M | Qwen2.5-7B | 22% | 70% | 21% | 68% |

**Учебная подпись / Fictional caption**

> При переносе Qwen2.5-7B → Gemma3-270M точность выросла.
>
> Accuracy improved when transferring from Qwen2.5-7B to Gemma3-270M.

**1.** Для M1 → M2 вычислите изменение точности относительно нативной точности источника и цели. / For M1 → M2, calculate the change relative to the native accuracy of the source and target.

**2.** Повторите расчёты для M2 → M1. / Repeat the calculations for M2 → M1.

| Направление / Direction | К источнику / vs. source (pp) | К цели / vs. target (pp) |
|---|---|---|
| M1 → M2 | `________` | `________` |
| M2 → M1 | `________` | `________` |

**3.** Достаточна ли исходная подпись для проверки вывода? Объясните. / Is the original caption sufficient to verify the claim? Explain.

`________________________________________________________`

**4.** Замените подпись одним проверяемым предложением, указав направление переноса, базу сравнения и разность точностей в процентных пунктах. / Rewrite the caption as one verifiable sentence stating the transfer direction, comparison baseline and accuracy difference in percentage points.

`________________________________________________________`

**Конец ученического листа / End of learner worksheet**
