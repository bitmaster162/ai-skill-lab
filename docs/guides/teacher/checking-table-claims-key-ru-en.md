# Можно ли верить подписи к таблице? / Can you trust a table caption?

## Только преподавателю / Instructor only

Выдавайте только ученический файл. Ключ в открытом репозитории доступен другим читателям. При преждевременном раскрытии ключа не оценивайте самостоятельность затронутой работы.

Share only the learner file. A key in a public repository is accessible to other readers. If disclosed early, do not assess the independence of the affected work.

Спорные подписи придуманы для упражнения. В обоих языках используется десятичная точка.

The disputed captions are fictional. Both languages use a decimal point.

## 1. Редакция публикации / Publication version

Table 1 · SigLIP2 → DINOv2 · позиция / position 6

Версии / Versions — [v2](https://arxiv.org/html/2603.12433v2), [v3](https://arxiv.org/html/2603.12433v3).

FFM — Final Feature Matching. No — базовый вариант без такой инициализации / baseline without this initialization.

| Расчёт / Calculation | Результат / Result (pp) |
|---|---:|
| v2, FFM − No | 53.8 − 56.7 = **−2.9** |
| v3, FFM − No | 53.8 − 50.7 = **+3.1** |
| FFM, v3 − v2 | 53.8 − 53.8 = **0.0** |
| No, v3 − v2 | 50.7 − 56.7 = **−6.0** |
| Разрыв / Margin, v3 − v2 | 3.1 − (−2.9) = **+6.0** |

В v2 FFM уступает No, в v3 превосходит его. Собственная точность FFM одинакова. Причина изменения опубликованного значения No по этим данным неизвестна.

FFM trails No in v2 and exceeds it in v3. FFM accuracy is unchanged. These data do not establish why the reported No value changed.

### Исправленная подпись / Corrected caption

**RU.** В позиции 6 таблицы 1 точность FFM составляет 53.8% в обеих версиях. Между v2 и v3 показатель No снизился на 6.0 п.п., а разрыв FFM − No увеличился на 6.0 п.п.

**EN.** At position 6 in Table 1, FFM accuracy is 53.8% in both versions. From v2 to v3, No decreased by 6.0 pp and the FFM − No margin increased by 6.0 pp.

### Оценивание / Scoring — 4 балла / points

1. Оба разрыва и смысл знаков, по 0.5 за версию. / Both margins and their meanings, 0.5 per version.
2. Изменения FFM и No вместе — 0.5, изменение разрыва — 0.5. / Changes in FFM and No together earn 0.5, and the margin change earns 0.5.
3. Вердикт и точная подпись с версиями — 1. / Verdict and accurate caption identifying both versions — 1.
4. Обоснованное ограничение причинного вывода — 1. / Justified limit on causal inference — 1.

## 2. Порог и округление / Thresholds and rounding

[Table 8, Appendix A.6.3](https://arxiv.org/html/2510.27413v2) · Orthogonal Procrustes · Llama-IT layer 19 · Gemma Scope 16k

Пороги заданы для упражнения. / The thresholds are defined for this exercise.

**MRR ≥ 0.85 и / and MPP ≥ 0.55**

Предельная ошибка округления каждого показателя — 0.005. / Maximum rounding error per metric is 0.005.

| Объём / Size | MRR | MPP | Нижняя граница MRR / Lower bound | Нижняя граница MPP / Lower bound |
|---|---:|---:|---:|---:|
| 1k | 0.36 | 0.15 | 0.355 | 0.145 |
| 10k | 0.85 | 0.68 | 0.845 | 0.675 |
| 50k | 0.94 | 0.87 | 0.935 | 0.865 |
| 100k | 0.96 | 0.89 | 0.955 | 0.885 |
| 250k | 0.97 | 0.91 | 0.965 | 0.905 |
| 500k | 0.97 | 0.92 | 0.965 | 0.915 |

По напечатанным значениям минимум составляет 10k. Для проверки гарантии вычитаем 0.005 из каждого показателя.

The displayed values give a minimum of 10k. To check the guarantee, subtract 0.005 from each metric.

В строке 10k нижняя граница MRR равна 0.845, что меньше 0.85. В строке 50k обе нижние границы удовлетворяют условиям.

At 10k, the MRR lower bound is 0.845, below 0.85. At 50k, both lower bounds meet the requirements.

**Контрпример / Counterexample**

MRR = 0.849, MPP = 0.681.

После округления получаются 0.85 и 0.68. Исходное значение MRR ниже порога.

These round to 0.85 and 0.68. The underlying MRR is below the threshold.

### Исправленная подпись / Corrected caption

**RU.** Среди шести приведённых объёмов 10k — минимум по напечатанным значениям, а 50k — минимум, гарантирующий выполнение обоих учебных порогов при указанном округлении. Вывод не охватывает статистическую неопределённость и промежуточные объёмы.

**EN.** Among the six listed sizes, 10k is the minimum using displayed values, while 50k is the minimum guaranteed to meet both exercise thresholds under the stated rounding. This conclusion does not cover statistical uncertainty or intermediate sizes.

### Оценивание / Scoring — 4 балла / points

1. Минимум по напечатанным значениям — 1. / Minimum using displayed values — 1.
2. Проверка нижних границ для 10k и 50k, по 0.5 за строку. / Lower-bound checks for 10k and 50k, 0.5 per row.
3. Вердикт, роль порога и уточнённая подпись с границами вывода — 1. / Verdict, threshold reasoning and corrected caption with scope — 1.
4. Совместимый с округлением контрпример и объяснение — 1. / A valid rounding-compatible counterexample and explanation — 1.

## 3. База сравнения / Comparison baseline

[Figure 3, левая часть / left panel](https://arxiv.org/html/2603.18908v3) · MMLU

M1 = Gemma3-270M, Native M1 = 22%.

M2 = Qwen2.5-7B, Native M2 = 70%.

Из точности после переноса вычитаем нативную точность выбранного эталона.

Subtract the selected baseline's native accuracy from the transferred accuracy.

| Направление / Direction | К источнику / vs. source (pp) | К цели / vs. target (pp) |
|---|---|---|
| M1 → M2 | 21 − 22 = **−1** | 21 − 70 = **−49** |
| M2 → M1 | 68 − 70 = **−2** | 68 − 22 = **+46** |

Исходная подпись не указывает эталон. Для обратного направления знак разности зависит от выбора эталона.

The original caption omits the baseline. For the reverse direction, the sign of the difference depends on the chosen baseline.

### Исправленная подпись / Corrected caption

**RU.** На MMLU при переносе Qwen2.5-7B → Gemma3-270M точность составляет 68%, что на 46 п.п. выше нативной точности целевой Gemma3-270M и на 2 п.п. ниже нативной точности исходной Qwen2.5-7B.

**EN.** On MMLU, Qwen2.5-7B → Gemma3-270M achieves 68% accuracy, 46 pp above the target Gemma3-270M's native accuracy and 2 pp below the source Qwen2.5-7B's native accuracy.

### Оценивание / Scoring — 4 балла / points

1. Прямое направление, по 0.5 за каждый эталон. / Forward direction, 0.5 per baseline.
2. Обратное направление, по 0.5 за каждый эталон. / Reverse direction, 0.5 per baseline.
3. Объяснение недостаточности исходной подписи — 1. / Explanation of why the original caption is insufficient — 1.
4. Проверяемое предложение с направлением переноса, разностью точностей в п.п. и явно указанной базой сравнения — 1. / A verifiable sentence identifying the transfer direction, accuracy difference in pp and explicit comparison baseline — 1.

## Итог / Total

**4 + 4 + 4 = 12 баллов / points**

Принимаются равнозначные формулировки с правильными числами, единицами и границами вывода.

Accept equivalent wording with correct values, units and scope.
