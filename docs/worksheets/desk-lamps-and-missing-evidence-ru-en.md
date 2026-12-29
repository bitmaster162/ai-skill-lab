# Какую лампу можно выбрать? / Which desk lamp qualifies?

**20 минут · 20 minutes** | AI Skill Lab

Две вымышленные модели, один стол и черновик ответа ИИ. Работайте на бумаге. Закройте уточнения и ключ до своего первого решения.

Two fictional models, one desk and a draft AI answer. Work on paper. Keep the updates and answer key covered until you have recorded your first decision.

## Карточки моделей / Model cards

| Характеристика / Specification | L | M |
|---|---|---|
| Толщина столешницы для зажима / Desk thickness supported by clamp | 10–45 мм / mm | 20–50 мм / mm |
| Освещённость / Illuminance | 520 лк на 40 см / 520 lux at 40 cm | 650 лк на 30 см / 650 lux at 30 cm |
| Кабель / Cable | В комплекте, длина не указана / Included, length unspecified | 2 м / 2 m |
| Таймер / Timer | Нет / None | 30 мин / 30 min |

## RU · Лист участника

### 1. Определите условия · 4 минуты

Столешница толщиной **45 мм**. По условию границы диапазонов включены. Проверьте три обязательных условия и одно предпочтение.

- **K1** — зажим подходит для этого стола.
- **K2** — освещённость не менее **500 лк на расстоянии 40 см**.
- **K3** — длина кабеля не менее **1,8 м**.
- **K4** — желательно наличие таймера. Если обе модели прошли K1–K3, выберите модель с таймером.

Для выбора нужны три подтверждённых «Да» по K1–K3. «Нет» означает, что условие нарушено. «Неизвестно» означает, что данных для вывода пока недостаточно.

### 2. Составьте запрос · 5 минут

Заполните пять полей. Запускать ИИ не требуется.

1. **Задача.** Какое решение нужно принять?
2. **Контекст.** Какие требования обязательны? Когда важен таймер?
3. **Факты.** Ограничьте ответ сведениями из двух карточек. Как обозначать пропуски?
4. **Результат.** Запросите таблицу из восьми оценок с краткими основаниями и условный выбор.
5. **Проверка.** Попросите указать, какие значения и условия измерения нужно уточнить вручную.

### 3. Проверьте черновик · 6 минут

> «Берите M. У неё 650 лк, значит, на 40 см света хватит. У обеих ламп кабель по 2 м».

Найдите два неподтверждённых утверждения. Заполните таблицу по исходным карточкам. В каждой ячейке запишите оценку и основание. Зафиксируйте первое решение и два точных вопроса до открытия уточнений.

| Модель | K1 · Зажим | K2 · Свет | K3 · Кабель | K4 · Таймер |
|---|---|---|---|---|
| L | ___ | ___ | ___ | ___ |
| M | ___ | ___ | ___ | ___ |

### 4. Сделайте второй проход · 5 минут

Сохраните первую таблицу. Откройте общую карточку уточнений ниже. Во второй таблице измените только ячейки, для которых появились новые данные. Укажите выбор, решающее условие и ответ на дополнительный вопрос. Сверьте обе версии с карточками.

## EN · Learner worksheet

### 1. Set the criteria · 4 minutes

The desktop is **45 mm** thick. Both ends of each range are included. Check three requirements and one preference.

- **K1** — the clamp fits this desk.
- **K2** — illuminance is at least **500 lux at 40 cm**.
- **K3** — the cable is at least **1.8 m** long.
- **K4** — a timer is preferred. If both models meet K1–K3, choose the one with a timer.

A model qualifies only with three confirmed Yes answers for K1–K3. No means the evidence rules it out for that criterion. Unknown means the evidence is insufficient.

### 2. Write a prompt · 5 minutes

Fill in five fields. You can do this without running an AI tool.

1. **Task.** What decision do you need to make?
2. **Context.** Which criteria are required? When does the timer matter?
3. **Facts.** Limit the answer to the two cards. How should missing information be marked?
4. **Result.** Ask for a table of eight ratings with short reasons and a conditional choice.
5. **Verification.** Ask which values and measurement conditions you need to check yourself.

### 3. Check the draft · 6 minutes

> “Choose M. It gives 650 lux, so it will meet the requirement at 40 cm. Both lamps have a 2 m cable.”

Find two unsupported claims. Complete the table from the original cards. Give a rating and a reason in each cell. Record your first decision and two precise questions before opening the updates.

| Model | K1 · Clamp | K2 · Light | K3 · Cable | K4 · Timer |
|---|---|---|---|---|
| L | ___ | ___ | ___ | ___ |
| M | ___ | ___ | ___ | ___ |

### 4. Make a second pass · 5 minutes

Keep your first table. Open the update card below. In a second table, change only the cells supported by new evidence. Record your choice, the deciding criterion and the answer to the follow-up question. Check both versions against the cards.

---

<details>
<summary>Уточнения для второго прохода / Second-pass updates</summary>

Вымышленные уточнения подтверждают длину кабеля L **1,80 м** и освещённость M **499 лк на 40 см**. Какую модель можно выбрать? Что изменится, если в отдельном варианте задачи у M на 40 см будет ровно **500 лк** при прочих равных?

The fictional updates confirm a **1.80 m** cable for L and **499 lux at 40 cm** for M. Which model qualifies? In a separate version of the exercise, what changes if M delivers exactly **500 lux at 40 cm** and all other facts stay the same?

| Модель / Model | K1 | K2 | K3 | K4 | Решение и основание / Decision and reason |
|---|---|---|---|---|---|
| L | ___ | ___ | ___ | ___ | ___ |
| M | ___ | ___ | ___ | ___ | ___ |

</details>

<details>
<summary>Ключ преподавателя / Instructor key</summary>

### Образец запроса / Sample prompt

**RU.** Сравни L и M для стола толщиной 45 мм. Примени K1–K3 как обязательные условия, а K4 используй для выбора между подходящими моделями. Бери факты только из карточек, пропуски отмечай «Неизвестно». Дай таблицу из двух строк и четырёх оценок в строке с краткими основаниями и условный вывод. Перечисли, что нужно проверить вручную.

**EN.** Compare L and M for a 45 mm desktop. Require K1–K3 and use K4 to choose between qualifying models. Use only the facts on the cards and label gaps Unknown. Give two rows of four ratings with short reasons and a conditional conclusion. List what I need to check myself.

### Первый проход / First pass

| Модель / Model | K1 | K2 | K3 | K4 |
|---|---|---|---|---|
| L | Да / Yes · 45 mm ∈ [10, 45] mm | Да / Yes · 520 lux ≥ 500 lux (40 cm) | Неизвестно / Unknown · длина не указана / length unspecified | Нет / No · таймера нет / no timer |
| M | Да / Yes · 45 mm ∈ [20, 50] mm | Неизвестно / Unknown · 30 cm ≠ 40 cm | Да / Yes · 2 m ≥ 1.8 m | Да / Yes · 30 min |

**Итого / Total** — 5 Да / Yes, 1 Нет / No, 2 Неизвестно / Unknown.

**RU.** Пока ни одна модель не прошла все три обязательные проверки. Длина 2 м указана только для M. По одному замеру M на 30 см нельзя установить освещённость на 40 см. К выбору можно вернуться после уточнений.

1. Какова длина кабеля модели L в метрах?
2. Сколько люкс даёт M на расстоянии 40 см в требуемом режиме?

**EN.** Neither model has cleared all three requirements yet. Only M lists a 2 m cable. A single reading for M at 30 cm cannot establish illuminance at 40 cm. Revisit the choice after checking the missing facts.

1. How many metres long is the cable supplied with L?
2. What is M’s measured illuminance in lux at 40 cm in the required operating mode?

### Второй проход / Second pass

**RU.** Меняются две ячейки. L/K3 → Да, поскольку 1,80 м ровно на границе. M/K2 → Нет, поскольку 499 < 500. Остальные шесть оценок сохраняются. Выберите **L**. Отсутствие таймера допустимо. В варианте с 500 лк M/K2 → Да. Обе модели подходят, и таймер даёт преимущество **M**.

**EN.** Two cells change. L/K3 → Yes because 1.80 m meets the minimum exactly. M/K2 → No because 499 < 500. The other six ratings stay the same. Choose **L**. The timer is optional. In the 500 lux variant, M/K2 → Yes. Both models qualify, so the timer gives **M** the advantage.

**Самопроверка.** Сохраните исходные карточки, запрос из пяти полей, обе таблицы и обоснование. Проверьте каждую из восьми ячеек по модели и критерию. Даже при верных итогах 5/1/2 отметки «Неизвестно» могут стоять в неверных ячейках.

**Self-check.** Keep the original cards, your five-field prompt, both tables and your reasoning. Check all eight cells by model and criterion. The totals can still be 5/1/2 if the two Unknown ratings are assigned to the wrong cells.

</details>

## Методика / Method

[Сравнение вариантов и второй проход](../../guides/aiskillab/ai-first-tasks-for-adults.ru.md) · [Comparing options and making a second pass](../../guides/aiskillab/ai-first-tasks-for-adults.en.md)
