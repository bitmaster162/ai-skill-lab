# Можно ли ещё использовать отчёт? / Can we still use the report?

## Ключ преподавателя / Instructor key

Раздайте только лист участника. Ключ открыт. Если участник заранее видел ответы, используйте задание для разбора.

Distribute only the participant worksheet. The key is public. If a participant has seen the answers, use the exercise for discussion.

| Карточка / Card | Возраст, с / Age, s | Интервалы / Bins | Макс. пауза, мин / Max gap, min | Итог / Decision | Причина / Reason |
|---|---|---|---|---|---|
| A | 300 ✓ | 4/4 ✓ | 12 ✓ | PASS | Обе границы включены. / Both limits are inclusive. |
| B | 303 × | 4/4 ✓ | 12 ✓ | FAIL | Уже в I прошло 301 с. / The report was already 301 s old at I. |
| C | 301 × | 4/4 ✓ | 12 ✓ | FAIL | Лимит истёк между I и U. / The age limit was crossed between I and U. |
| D | 240 ✓ | 4/4 ✓ | 19 × | FAIL | Между отметками 14:00 и 14:19 прошло 19 минут. / There are 19 minutes between 14:00 and 14:19. |
| E | 240 ✓ | 3/4 × | 11 ✓ | FAIL | Интервал `[20,30)` пуст. / The interval `[20,30)` is empty. |
| F | — | — | — | STOP | Копия не совпала с эталоном. / The copy failed the comparison against the reference. |

### 1. Когда считать возраст? / When should you check age?

При открытии прошло 60 с. Такая проверка ошибочно пропустит B и C. В момент I на карточке B прошло 301 с, на C всего 295 с. Проверка только в I ошибочно пропустит C. Последняя допустимая секунда — 14:45:00 UTC. Копия на A и C проверена в одно и то же время, но решение на C принято на секунду позже.

At opening the report was 60 s old. That check would incorrectly pass B and C. At I the age was 301 s on B and only 295 s on C. Checking only at I would incorrectly pass C. The last allowed second is 14:45:00 UTC. A and C have the same verification time, but the decision on C comes one second later.

Проверка копии не обнуляет возраст. Сначала подтвердите совпадение, затем проверьте возраст с момента выпуска на момент решения.

Checking the copy does not reset its age. First verify the match, then check the time from issue to the decision.

### 2. Что измеряют два условия? / What do the two tests measure?

| Ряд / Series | Номера интервалов по порядку / Bin numbers in order | Паузы, мин / Gaps, min |
|---|---|---|
| R | 1, 2, 3, 4 | 12, 9, 9 |
| S | 1, 2, 3, 4 | 19, 6, 10 |
| T | 1, 2, 2, 4 | 7, 7, 11 |

D показывает, что полное покрытие допускает слишком длинную паузу. На E все паузы укладываются в предел, но отметки 12 и 19 попали во второй интервал, а 30 открывает четвёртый. Четыре отметки заняли всего три интервала.

D shows that complete coverage can coexist with an excessive gap. On E every gap is within the limit, yet minutes 12 and 19 fall in the second bin and minute 30 starts the fourth. Four observations occupy only three bins.

Пустой интервал говорит лишь об отсутствии отметки в этом ряду. Причина неизвестна. Даже допустимые паузы между отметками не доказывают непрерывную работу прибора.

An empty bin tells us only that this series has no observation in that bin. The cause is unknown. Even acceptable gaps between observations cannot establish uninterrupted operation of the instrument.

**Для разбора / Teaching note.** Если участник отклонил A, отдельно проверьте отметки у 300 с и 12 мин. По одному итогу нельзя понять, какую границу он исключил. / If a participant rejects A, check the marks for 300 s and 12 min separately. The decision alone cannot tell you which limit they treated as exclusive.
