# Как проверить перенос навыка после подсказки / Testing skill transfer after a cue

## Русский

Если человек справился с подсказкой, это ещё не значит, что завтра он справится сам. Ниже — протокол небольшого пилота. Его можно провести с листом бумаги и наблюдателем; наушник нужен только если участник предпочитает услышать запрошенную подсказку.

**Пример навыка:** спланировать честное сравнение двух вариантов. Подготовьте четыре разные задачи одной предполагаемой сложности. Показывайте по одной, без готовых ответов.

| Этап | Что делает участник |
|---|---|
| T0: до помощи | Решает первую задачу самостоятельно. Фиксирует ответ до открытия критериев. |
| T1: с помощью по запросу | Решает вторую задачу. По каждому шагу отдельно отмечается максимальная поддержка: 0 — сам, 1 — после паузы, 2 — после кодовой подсказки, 3 — после полного объяснения. |
| T2: сразу без ИИ | Решает новую задачу без подсказок. |
| T3: через сутки без ИИ | Решает ещё одну новую задачу без подсказок. |

Во всех четырёх попытках один и тот же наблюдатель оценивает четыре признака: выделен один фактор, сохранены хотя бы два других условия, определены результат и способ измерения, организованы сравнимые попытки. Каждый выполненный критерий — 25 процентных пунктов. Уровень помощи **не входит** в балл правильности. Самооценку пометьте отдельно. Запишите также умственное усилие (1–9), фрустрацию (0–100) и число прерываний.

**Как читать результат:** T3 − T0 показывает разницу с исходной самостоятельной попыткой; T1 − T3 показывает разрыв между попыткой, где была доступна помощь, и самостоятельной попыткой через сутки. Обе разницы выражены в процентных пунктах. T3/T2 — отношение отложенного результата к немедленному; при T2=0 оно не определено. Например, для 25%, 100%, 75%, 50% получатся +25 п.п., 50 п.п. и 0,67. По одному такому наблюдению нельзя заключить, что улучшение вызвал ИИ.

Учтите обучение самой проверкой: в двух экспериментах с запоминанием текста свободное воспроизведение без обратной связи улучшало удержание материала через 2 дня или неделю по сравнению с повторным чтением ([Roediger и Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x)). Это не доказательство переноса навыка проектирования. До T3 не раскрывайте ответы и критерии вне предусмотренной помощи; фиксируйте любую промежуточную тренировку. Если нужен причинный эффект подсказок, предусмотрите сравнимую группу без подсказок с теми же T0–T3, временем и нецелевой практикой; распределите варианты задач заранее так, чтобы конкретная версия не совпадала всегда с одним этапом.

**Два разных решения.** В начальном пилоте не увеличивайте нагрузку или масштаб, если T2 ниже T0, фрустрация выше 60/100 или было прерывание. Для отдельной многодневной практики: если точность снизилась **более чем на 15 п.п.** относительно сопоставимого предыдущего календарного дня либо текущая фрустрация выше 65/100, на одну сессию вернитесь к предыдущей задержке подсказки. Без сопоставимого вчерашнего наблюдения спад неизвестен; T2 и T3 его не заменяют. Эти пороги пробные, не клинические нормы.

**Граница проверки:** локальный прототип прошёл 28 из 28 синтетических проверок логики и интерфейса. Испытаний с участниками не проводилось. Не подтверждены ни равная трудность задач, ни образовательный эффект, ни доступность пилота на рабочем сайте.

## English

Completing a task with a cue does not establish that the learner can repeat the skill tomorrow. To run this small pilot, prepare four distinct tasks of intended comparable difficulty. Show them one at a time. Paper and one observer are sufficient; an earbud is optional for reading a requested cue aloud.

1. **T0:** solve the first task without help. Lock the response before revealing the scoring rubric.
2. **T1:** try the second task with help on request. For each step record the highest support used: 0 independent, 1 after a pause, 2 cue word, 3 full explanation.
3. **T2:** try a new variant immediately, without AI.
4. **T3:** try a different variant about a day later, without AI.

For a fair-comparison design task, give one point for each of four criteria: isolate one factor; hold at least two other conditions constant; define the outcome and its measurement; arrange comparable trials. Convert to percentages. Score **performance and assistance separately**. Keep the rater consistent, mark self-ratings as such, and record mental effort (1–9), frustration (0–100) and interruptions.

T3 − T0 is the difference from baseline. T1 − T3 is the difference between performance with help available and next-day unaided performance. Both are percentage-point differences. T3/T2 is the delayed-to-immediate ratio; it is undefined when T2 is zero. Scores of 25%, 100%, 75%, 50% yield +25 pp, 50 pp and 0.67. These descriptive quantities do not identify an AI treatment effect.

Account for learning through testing itself: in two prose-memory experiments, free recall without feedback improved retention after two days or one week relative to restudy ([Roediger and Karpicke, 2006](https://doi.org/10.1111/j.1467-9280.2006.01693.x)). This does not establish transfer of design skills. Until T3, do not reveal answers or scoring criteria outside the planned assistance; record any intervening practice. To estimate a causal cue effect, use a comparable no-cue group with the same T0–T3 testing, time and non-target practice, and assign task versions in advance so a specific version is not always tied to one stage.

Do not scale the initial pilot if T2 is below T0, frustration exceeds 60/100 or an interruption occurred. In a **separate daily practice rule**, return to the previous cue delay for one session if matched accuracy drops by more than 15 pp from the preceding calendar day, or current frustration exceeds 65/100. Without comparable prior-day data the decline is unknown, not zero. Do not use T2/T3 as a substitute. These are provisional pilot rules, not clinical cutoffs.

**Validation boundary:** the local prototype passed 28 of 28 synthetic logic and interface checks. There were no human participants. Task equivalence, educational effectiveness and availability on a live site have not been established.
