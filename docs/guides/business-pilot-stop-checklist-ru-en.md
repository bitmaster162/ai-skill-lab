# Когда остановить ИИ-пилот? / When should an AI pilot stop?

**RU.** Два проверяющих читают разные языковые версии. Каждый записывает решение и причину. Сравните ответы на границе, где одна секунда меняет решение.

**EN.** Two reviewers each read one language version. Record your decision and reason separately. Compare answers at the point where one second changes the decision.

## Чек-лист на один проход / One-pass checklist

| RU | EN |
| --- | --- |
| ☐ Для обоих способов задайте одну и ту же задачу, объём работы и критерий готовности. От какого события до какого вы измеряете полный проход? | ☐ Use the same task, workload and acceptance criterion for both methods. What marks the start and end of a full pass? |
| ☐ Проходов в неделю — `_____`. Сколько времени от начала до конца занимает один проход прежним способом (M)? `_____` мин `_____` с | ☐ Passes per week — `_____`. How much time elapses from start to finish for one pass of the existing workflow (M)? `_____` min `_____` s |
| ☐ Что человек сверяет с источником? `_____` Сколько заняла сама проверка ответа ИИ (V)? `_____` мин `_____` с. Ориентир для планирования — 2–3 минуты. Фактическое время может отличаться. | ☐ What does the reviewer check against the source? `_____` How long did human verification of the AI output alone take (V)? `_____` min `_____` s. Use 2–3 minutes as a planning target. Actual review time may vary. |
| ☐ **STOP**, если источников недостаточно, права на данные неясны, нет владельца процесса или проверка ответа ИИ человеком занимает **не меньше времени**, чем прежний процесс (V ≥ M). | ☐ **STOP** if sources are insufficient, data rights are unclear, there is no process owner, or human verification of the AI output takes **at least as long as** the existing workflow (V ≥ M). |

**RU.** Сначала проверьте все основания для STOP. Если ни одно не установлено, а замера нет, запишите «неизвестно» и повторите замер. При V < M измерьте новый проход целиком, включая подготовку и исправления. Одной быстрой проверки мало, чтобы подтвердить экономию или разрешить запуск.

**EN.** Check all STOP conditions first. If none is established and a timing is missing, mark it “unknown” and time the task again. When V < M, time the entire new pass, including preparation and corrections. A quick review alone cannot establish time savings or authorise rollout.

## Вымышленный пример / Fictional example

**RU.** Редактор проверяет расписание шести занятий по исходной таблице. При ручной работе от открытия таблицы до утверждения расписания проходит 2 мин 30 с. Источник полный, права подтверждены, владелец назначен. Рассмотрите три варианта времени сверки одного черновика. В каждом случае решите, сработало ли правило STOP. Сравнивайте секунды без округления.

**EN.** An editor checks a six-class timetable against a source table. The manual pass takes 2 min 30 s from opening the table to approving the timetable. The source is complete, data rights are confirmed and an owner is assigned. Consider three possible review times for one draft. Does the STOP rule apply in each case? Compare seconds without rounding.

| V (мин:с / min:s) | 2:29 | 2:30 | 2:31 |
| --- | --- | --- | --- |
| STOP? | `_____` | `_____` | `_____` |

**Проверьте перевод / Check the translation.** Предложена замена всего правила STOP одной фразой. На каком замере теряется точная граница? Что ещё пропущено? / A reviewer proposes replacing the entire STOP rule with one sentence. Which timing exposes the boundary error? What else is missing?

> Stop only if verification takes longer than the existing workflow.

<details>
<summary>Ключ / Answer key</summary>

**RU.** M = 150 с. При 149 с оснований для STOP по времени нет. При 150 и 151 с — STOP. Все три замера укладываются в 2–3 минуты. Слово *longer* («дольше») пропускает равенство. Из-за *only* («только») при 149 с даже отсутствие владельца не остановило бы пилот. В исходном правиле все три основания, не связанные со временем, действуют независимо.

**EN.** M = 150 s. At 149 s there is no time-based reason to stop. At 150 and 151 s the result is STOP. All three times fall within 2–3 minutes. “Longer” misses equality. With “only”, even a missing owner would fail to stop the pilot at 149 s. Under the original rule, each of the three other conditions independently triggers STOP.

</details>

## Источники / Sources

[AI Skill Lab · RU · время одного прохода и ориентир / time per pass and target](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/guides/aiskillab/ai-pilot-for-small-business.ru.md#L111-L115) · [RU · STOP](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/guides/aiskillab/ai-pilot-for-small-business.ru.md#L87) · [EN · STOP](https://github.com/bitmaster162/ai-skill-lab/blob/64022f8e02172ff75e9d36150a237d9b2b51ffa0/guides/aiskillab/ai-pilot-for-small-business.en.md#L87)
