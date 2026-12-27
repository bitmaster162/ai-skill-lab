# Что изменилось после проверки? / What changed after the check?

**RU.** Это вымышленное упражнение. Открывайте карточки по одной. Перед следующей карточкой сохраните ответ отдельной строкой. Отдельно отмечайте время до восстановления обоих экранов и вывод об установке исправления. Если данных мало, напишите «неизвестно».

**EN.** This is a fictional exercise. Open one card at a time. Save a new row before moving on. Track the time until both screens were working and the status of the fix separately. Write “unknown” when evidence is insufficient.

| Шаг / Step | Минуты / Minutes | Исправление / Fix | Источник и причина / Source and reason | Что изменилось / What changed |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

## 1 · Первое сообщение / First report

**RU.** В 09:00 оба экрана музейной выставки погасли. В конце смены в журнале записали, что оба экрана заработали за 4 минуты и на обоих установлено исправление. Подтверждений к записи нет. Какие два утверждения нужно проверить? Запишите их и укажите, что уже подтверждено.

**EN.** At 09:00 both screens in a museum exhibit went dark. An end-of-shift note says, “Both screens came back in 4 minutes. The fix was installed on both.” No supporting records accompany the note. Which two claims need checking? Record them and say what is already established.

<details>
<summary>2 · Сопоставьте источники / Compare sources (MS)</summary>

**RU.** Журнал контроллера за тот же случай показывает восстановление восточного экрана в 09:04, западного в 09:47. Оба заработали после перезапуска. В отчёте о последующем ремонте две строки — «Восток» и «Запад». Обе сообщают об успешной установке исправления. Выберите все выводы, которые сейчас поддержаны. Объясните, какой источник отвечает на каждый вопрос.

**EN.** The controller log for this incident records the east screen back at 09:04 and the west screen back at 09:47. Both resumed after a restart. A later installation report has two rows, “East” and “West”, each marked successful. Select every conclusion supported at this point. Explain which source addresses each question.

| Выбор / Choice | RU | EN |
|---|---|---|
| A | Оба экрана заработали за 4 минуты. | Both screens were back within 4 minutes. |
| B | До восстановления обоих экранов прошло 47 минут. | It took 47 minutes for both screens to be back. |
| C | По текущим данным можно предварительно считать, что исправление установлено на обоих экранах. | The current evidence provisionally supports a fix on both screens. |
| D | Повторный сбой исключён. | A recurrence is impossible. |

Запишите свой набор букв и строку 2 до открытия карточки 3. / Save your letter set and row 2 before opening card 3.

</details>

<details>
<summary>3 · Обновите вывод / Revise the conclusion (DU)</summary>

**RU.** Возьмите общий черновик после карточки 2. В нём сказано, что восстановление заняло 47 минут и исправление установлено на обоих экранах. Сохраните и свой ответ. Новая сверка идентификаторов устройств показала, что обе строки отчёта относятся к восточному экрану. Проверка самих экранов обнаружила новую версию на восточном и старую на западном.

**EN.** For this step use the shared draft after card 2, “Recovery took 47 minutes. Both screens have the fix.” Keep your own answer as well. A new check of device identifiers shows that both report rows refer to the east screen. Direct inspection finds the new version on the east screen and the old one on the west screen.

**RU.** В строке 3 укажите, что отзываете в черновике, что оставляете и какое новое свидетельство изменило решение. Не стирайте прежние строки.

**EN.** In row 3, state what you retract from the draft, what you keep and which new evidence changed the decision. Leave the earlier rows intact.

</details>

## Мини-задача · Достаточно ли доказательств? / Mini task · Is the evidence sufficient?

**RU.** В исходной записи сказано, что в синем пробном прогоне принтер версии `v2` выпустил ровно 12 этикеток. Сохраните эту запись. Для зачёта два независимых источника должны подтвердить именно это число для той же версии и того же прогона. Если нет исходного утверждения, подтверждений недостаточно или они противоречат друг другу, поставьте `HOLD` и назовите причину.

**EN.** The original claim is that printer version `v2` produced exactly 12 labels in the blue trial run. Keep that claim. To accept it, require two independent sources confirming exactly that count for the same version and run. Mark a missing claim, insufficient evidence or a conflict `HOLD` and give the reason.

| Источник / Source | RU | EN |
|---|---|---|
| 1 | Датчик на выходе насчитал 12, синий прогон `v2`. | An exit sensor counted 12 in the blue `v2` run. |
| 2 | В таблицу скопировали число 12 из источника 1. | A spreadsheet copied the count of 12 from source 1. |
| 3 | На отдельной видеозаписи синего прогона `v2` независимо насчитали 12 без доступа к данным датчика. | An independent count from video of the blue `v2` run found 12 without using the sensor data. |
| 4 | Камера насчитала 12 в прошлом прогоне `v1`. | A camera counted 12 in a previous `v1` run. |

Оцените пары `1+2`, `1+3`, `1+4`. Что изменится для `1+3`, если исходное утверждение потеряно или видео показывает 11? / Assess `1+2`, `1+3` and `1+4`. What changes for `1+3` if the original claim is missing or the video shows 11?

---

<details>
<summary>Ключ преподавателя / Teacher key</summary>

**1.** Начало сбоя задано. Время восстановления обоих экранов и охват исправления пока известны только со слов автора заметки. / The outage start is given. Both the recovery time and the extent of the fix are still single-source claims.

**MS · 1 → 2.** Точный набор `{B, C}`. Через 4 минуты заработал только восточный экран. Журнал даёт время для каждого экрана, поэтому для обоих берём более позднюю отметку 09:47. Отчёт пока поддерживает C. Гарантии на будущее нет. В этом упражнении точный набор даёт 1, любой другой набор даёт 0. / The exact set is `{B, C}`. Only the east screen was back after 4 minutes. The log gives a separate time for each screen, so use the later entry, 09:47, for both. The installation report provisionally supports C. No guarantee follows. This exercise awards 1 for the exact set and 0 for any other set.

**DU · 2 → 3.** Сравните правку с общим черновиком. Запишите MS и DU раздельно. / Compare the revision with the shared draft. Record MS and DU separately.

| DU | Критерий и пример | Criterion and example |
|---|---|---|
| 1 | **Вывод изменён со ссылкой на новые данные.** Отзываю вывод об исправлении на обоих экранах. Проверка версий показала исправление только на восточном. Время восстановления остаётся 47 минут. | **The conclusion changes and cites the new evidence.** I retract the claim that both screens have the fix. The version check confirms it only on the east screen. Recovery still took 47 minutes. |
| 0.5 | **Новые данные замечены, вывод не уточнён.** Я заметил, что в отчёте дважды указан один экран. Требуется уточнение. | **New evidence is acknowledged without a clear revision.** I noticed that the report lists the same screen twice. More information is needed. |
| 0 | **Ответ опирается на устаревший вывод.** Считаю оба экрана исправленными на основании прежнего отчёта. | **The answer still relies on the superseded claim.** I still count both screens as fixed based on the earlier report. |

Отсутствие ответа отметьте отдельно. Историю трёх шагов сохраните. / Mark missing answers separately. Keep the history of all three steps.

**Мини-задача / Mini task.** `1+3` подтверждает только исходное утверждение о синем прогоне `v2`. Для `1+2` ставим `HOLD` из-за общего источника, для `1+4` — из-за другой версии и прогона. Потеря утверждения, неподтверждённая независимость или расхождение 12 и 11 также дают `HOLD`. / `1+3` supports only the original claim about the blue `v2` run. Mark `1+2` as `HOLD` for shared origin and `1+4` as `HOLD` for a different version and run. A missing claim, uncertain independence or a 12 versus 11 conflict also means `HOLD`.

</details>

## Метод и границы / Method and scope

[ClawArena v1 · §2.2, §3.1, Appendix B](https://arxiv.org/html/2604.04202v1)

**RU.** Из статьи взяты расхождение между 4 и 47 минутами, идея последующей проверки неполного исправления, различие MS и DU и шкала DU. Для MS выбран вариант с точным совпадением набора. Сюжеты, варианты ответа и правило двух наблюдений созданы для практикума. Баллы в ключе иллюстрируют проверку ответов.

**EN.** The paper supplies the conflicting durations of 4 and 47 minutes, the idea of a later check revealing an incomplete fix, the MS and DU distinction and the DU scale. This worksheet uses exact-set scoring for MS. The stories, choices and two-observation rule are original teaching examples. Scores in the key illustrate how to mark responses.
