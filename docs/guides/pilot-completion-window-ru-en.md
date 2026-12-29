# Достигнут ли порог пилота? / Did the pilot reach its target?

AI Skill Lab · [Pilot Simulator](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/workshop/WorkshopBusiness.tsx#L24) · [Решение / Decision preparation](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/components/PilotSimulator.tsx#L11-L16)

## RU · Решение на 72-м часу

ИИ составил записку о вымышленном учебном планировщике. «Четыре из десяти установок показали активность на второй день. Цель 40% достигнута». Проверьте вывод на бумаге. До просмотра ключа запишите **показатель, границы результата и следующий шаг ответственного**.

**Договорённость до пилота.** Зафиксированы десять установок. Цель — не менее 40% установок с двумя или более завершёнными действиями за первые 48 часов каждой установки. Можно дважды выполнить одно задание с разными номерами событий. Состав группы больше не меняется.

**Как читать данные.** Старт отсчитывается в часах от начала пилота. Действия указаны в часах от установки. P — составить план, R — подвести итог. Например, `P1@2` означает действие P с номером 1 через два часа. Номер уникален внутри установки. Точный повтор учитывается один раз. При разном содержании одного номера сначала выясните причину. Прочерк означает отсутствие событий.

Срез полон до часа 72, исключая саму границу. Учитывайте возраст от 0 включительно до 48 исключительно. Два действия уже дают «да». Если их меньше, ставьте «нет» только при полном окне наблюдения, иначе «пока неизвестно».

**Правило.** Разделите число «да» на размер группы для нижней границы. Для верхней прибавьте к числу «да» все открытые случаи и снова разделите на размер группы. Если нижняя граница достигает порога, цель выполнена. Если верхняя ниже порога, цель не выполнена. Иначе отложите вывод.

## EN · Decision at hour 72

An AI draft about a fictional study planner says “Four of ten installs showed activity on day two. We met the 40% goal.” Check the conclusion on paper. Before reading the key, write down **the metric, the range of possible outcomes and the reviewer's next step**.

**Agreed before the pilot.** Freeze the group at ten installs. At least 40% must complete two or more actions in their own first 48 hours. Two completions of the same task with different event numbers count. No new installs enter this group.

**Reading the data.** Start is in hours from pilot launch. Action times are hours since installation. P means making a plan and R means reviewing it. For example, `P1@2` means action P with event number 1 at age two hours. Event numbers are local to each install. Count exact replays once. Resolve conflicting records for a number before scoring. A dash means no events.

The snapshot covers everything before hour 72. Count ages from 0 inclusive to 48 exclusive. Two actions already establish a yes. With fewer actions, mark no only after the window closes. Otherwise mark unknown.

**Rule.** Divide confirmed successes by group size for the lower bound. Add open cases to successes and divide by the same group size for the upper bound. The target is met if the lower bound reaches it and missed if the upper bound falls below it. Otherwise defer judgement.

## Журнал / Event log

| Установка / Install | Старт / Start | События / Events |
| --- | ---: | --- |
| A | 0 | `P1@2 R2@9` |
| B | 4 | `P1@1 P2@25` |
| C | 12 | `P1@1 P1@1` |
| D | 18 | `R1@24` |
| E | 20 | `P1@30 R2@48` |
| F | 24 | – |
| G | 40 | `P1@1 R2@28` |
| H | 50 | `P1@1` |
| I | 58 | – |
| J | 70 | `P1@1` |

## Ключ / Answer key

| Правило / Rule | Да / Yes | Нет / No | Открыто / Unknown | Диапазон / Range |
| --- | --- | --- | --- | --- |
| **Два действия / Two actions** | A, B, G | C, D, E, F | H, I, J | **30–60%** |
| Хотя бы одно действие в возрасте `[24, 48)` ч / Any action at age `[24, 48)` h | B, D, E, G | A, C, F | H, I, J | 40–70% |
| Оба вида действий за первые 48 ч / Both action types in the first 48 h | A, G | B, C, D, E, F | H, I, J | 20–50% |

### RU · Записка для решения

**HOLD.** Нижняя граница равна 3/10. Если все три открытых случая выполнят условие, получится 6/10. Порог 4/10 лежит внутри этого диапазона. Отношение 2/6 по установкам с закрытым окном отвечает на другой вопрос и теряет уже подтверждённый результат G. Активность на второй день здесь измерена по завершённым действиям. Даже первое действие D попало в этот показатель.

**Проверки.** Если посчитать повтор C или включить событие E ровно через 48 часов, любая из этих ошибок даст ложное четвёртое «да». У G второе действие пришлось на час 40 + 28 = 68. Оно уже видно. У F полные 48 часов без действий.

**Что изменит решение.** Попросите ответственного проверить тот же состав группы. Если у H появится `R2@23` в момент 50 + 23 = 73, то к часу 74 будут подтверждены 4/10. Это событие произошло до начала второго дня H. Последнее окно закроется через 70 + 48 = 118 часов от начала пилота. Если новых действий вообще не будет, итог составит 3/10, ниже цели.

### EN · Decision brief

**HOLD.** The lower bound is 3/10. If all three open cases qualify, the result reaches 6/10. The 4/10 target lies inside this range. Restricting the calculation to closed windows yields 2/6, changes the question and drops G's confirmed success. The day-two measure here uses completed actions. Even D's first action qualifies for it.

**Checks.** Counting either C's replay or E's event at exactly 48 hours produces a false fourth yes. G's second action occurred at pilot hour 40 + 28 = 68 and is already visible. F had a full 48 hours with no actions.

**What would change the decision.** Have the owner check the same group. If H records `R2@23` at 50 + 23 = 73, the snapshot at hour 74 confirms 4/10. That event occurred before H's second day began. If instead no new actions occur, the final result will be 3/10, below target, when the last window closes at 70 + 48 = 118.

### Самопроверка / Cross-check

Проверка по абсолютным часам совпала с расчётом по возрасту во всех 30 ячейках. Восемь вариантов исхода для H, I и J дают от трёх до шести успехов. Это границы для вымышленной группы. Они не оценивают вероятность, пользу продукта или готовность к выпуску.

An independent check using pilot clock times matched all 30 classifications by install age. The eight possible outcomes for H, I and J yield three to six successes. These bounds apply to the fictional group. They give no estimate of probability, product benefit or release readiness.
