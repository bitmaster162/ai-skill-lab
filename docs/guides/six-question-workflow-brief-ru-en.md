# Шесть вопросов о рабочем процессе / Six questions about a workflow

**RU.** Выберите одну повторяющуюся задачу. Для внутреннего обсуждения пилота замените многоточия в столбце RU своими ответами. Указывайте роли, категории данных и сводные замеры. Берите только вымышленные примеры без реальных записей, имён и контактов. Если ответа нет, впишите **UNKNOWN**. Пропуск нельзя считать нулём или разрешением.

**EN.** Pick one recurring task. Replace the ellipses in the EN column with your answers for an internal pilot review. Use roles, data categories and aggregate measurements. Use only fictional examples without real records, names or contact details. Enter **UNKNOWN** for any missing answer. A blank cannot count as zero or permission.

## Рабочий лист / Worksheet

| № | RU | EN |
|---|---|---|
| 1 | **Процесс.** Что нужно улучшить? … Один проход начинается с … и заканчивается, когда … | **Workflow.** What needs improvement? … One run starts with … and ends when … |
| 2 | **Ответственность.** Кто выполняет задачу сейчас? … Кто проверяет черновик? … Кто внутри команды принимает результат и отвечает за процесс после передачи? … | **Responsibility.** Who does the work now? … Who checks the draft? … Which internal owner accepts the result and remains responsible after handoff? … |
| 3 | **Частота.** … проходов за … (неделю или месяц). **Длительность.** По прежнему способу один полный проход занимает … минут. Это замер или оценка? … | **Frequency.** … runs per … (week or month). **Duration.** One full run using the current method takes … minutes. Measured or estimated? … |
| 4 | **Данные и права.** Виды источников … Достаточно ли их для задачи? … Что исключаем? … Разрешена ли обработка оставшихся данных в выбранном сервисе для этой цели? Да / нет / UNKNOWN. Ответ … | **Data and rights.** Source types … Do they cover the task? … What must be excluded? … May the selected service process the remaining data for this purpose? Yes / no / UNKNOWN. Answer … |
| 5 | **Качество.** Нужный результат … Что должно совпасть с источником? … Замерьте за один проход отдельно проверку человеком (… мин) и исправления (… мин). | **Quality.** Expected result … What must match the source? … Record separate times per run for human verification (… min) and corrections (… min). |
| 6 | **Ошибка и ручная остановка.** Что произойдёт при неверном числе или факте? … Перед каким действием человек останавливает процесс? … Кто решает, можно ли продолжать? … Как выполнить задачу вручную? … | **Error and human control.** What happens if a number or fact is wrong? … Before which action must a person pause the process? … Who decides whether to proceed? … How can the team complete the task manually? … |

## Решение по листу / Worksheet decision

**RU.** Примените первую подходящую строку. Сравнивайте одинаковый объём работы за один проход. ИИ готовит только черновик. Решение остаётся за человеком.

**EN.** Use the first matching row. Compare the same scope of work for one run. AI produces a draft only. A person decides what happens next.

| Статус / Status | RU | EN |
|---|---|---|
| **STOP** | Остановитесь при любом из этих условий. Источников недостаточно. Обработка запрещена или разрешение не подтверждено. Ответственный владелец не подтверждён. Проверка человеком занимает не меньше времени, чем прежний процесс. Зафиксируйте причину и вернитесь к ручному способу. | Sources are insufficient, processing permission is denied or unclear, no accountable owner is confirmed, or human verification takes at least as long as the current process. Record the reason and use the manual method. |
| **HOLD** | Остались другие ответы UNKNOWN, время известно лишь по оценке или не указан хотя бы один из трёх пунктов — критерий качества, точка остановки, ручной способ. Запишите, что нужно уточнить и кто это проверит. | Other answers remain UNKNOWN, timing is only an estimate, or the quality check, human checkpoint or manual fallback is missing. Record what needs clarification and who will check it. |
| **REVIEW** | Все ответы есть, контрольные действия определены, проверка быстрее прежнего процесса. Передайте лист владельцу для решения о тесте. Отдельно учтите исправления. Сам по себе этот статус не разрешает запуск. | Answers are complete, controls are defined and verification is faster than the current process. Give the worksheet to the owner to consider a test. Account for corrections separately. This status alone gives no approval to launch. |

**Решение / Decision** … · **Основание / Reason** … · **Следующий шаг и роль / Next step and responsible role** …

**RU · Вымышленный пример.** Команда составляет 12 сводок в неделю. Время на одну сводку вручную неизвестно. При прочих заполненных пунктах и отсутствии причин для остановки это **HOLD**. Затем команда замерила 7 минут на сводку вручную и 7 минут только на сверку черновика. Даже при 0 минут на исправления это **STOP**.

**EN · Fictional example.** A team prepares 12 summaries a week. The time to prepare one summary manually is unknown. With all other answers complete and no stop condition, this is **HOLD**. The team then measures 7 minutes to prepare one summary manually and 7 minutes just to verify the draft. Even with 0 minutes of corrections, this is **STOP**.

## Что спрашивают исходные материалы / What the original prompts ask

**RU.** В обеих языковых версиях руководства и обеих подсказках Start встречаются все шесть тем (6 × 2 языка × 2 места = **24/24**). Подсчёт отражает только наличие тем. Он не подтверждает, что все уточнения реализованы в виде полей. В Start список для копирования и форма заявки показаны отдельно. По списку нельзя установить, какие поля формы обязательны и как они проверяются.

**EN.** All six topics appear in both languages in the guide and the Start prompt (6 × 2 languages × 2 locations = **24/24**). This counts topics only. It does not establish that every detail has a corresponding form field. Start presents the copyable list and the application form separately. The list cannot establish which form fields are required or how they are validated.

| № | RU | EN |
|---|---|---|
| 1 | Оба руководства просят выбрать одну повторяющуюся задачу. Обе подсказки Start спрашивают, какой процесс улучшить. | Both guides ask for one recurring task. Both Start prompts ask which process to improve. |
| 2 | Start спрашивает об исполнителе и владельце. В руководстве RU уточняется, кто примет результат, в EN — кто будет отвечать за процесс и проверять его после передачи. | Start asks who performs and owns the work. The RU guide asks who accepts the result. The EN guide asks who owns and reviews the process after handoff. |
| 3 | Оба руководства задают период (неделя или месяц). Только список RU отдельно спрашивает длительность прохода. Start спрашивает о частоте без указания периода и длительности. | Both guides specify a week or month. Only the RU checklist also asks for time per run. Start asks how often the task repeats without specifying a period or duration. |
| 4 | Start спрашивает об источниках. Руководство RU выделяет персональные данные и коммерческую тайну, EN — границы приватности. В обоих руководствах разрешение на обработку проверяется отдельно от шести вопросов. | Start asks about inputs. The RU guide highlights personal data and trade secrets. The EN guide asks about privacy boundaries. Both guides address processing permission outside the six questions. |
| 5 | Start спрашивает о хорошем результате. В списке RU приведены 2–3 минуты на проверку, EN спрашивает, как быстро человек может проверить результат. В обоих руководствах есть и отдельный пример на 2–5 минут. Для решения нужен собственный замер. | Start asks what a good result looks like. The RU checklist suggests a 2–3 minute check. The EN checklist asks how quickly a person can verify the result. Both guides also give a separate 2–5 minute example. Use your own measurements for the decision. |
| 6 | Start спрашивает о последствиях ошибки. Оба руководства дополнительно просят указать точку ручной проверки. | Start asks about the consequences of an error. Both guides also ask where a human must intervene. |

**RU.** Условие STOP взято из руководств. HOLD и REVIEW помогают разобрать ответы в этом листе.

**EN.** The STOP rule comes from the guides. HOLD and REVIEW are worksheet labels for sorting the answers.

### Источники / Sources

- Шесть вопросов / Six questions — [RU](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/guides/aiskillab/ai-pilot-for-small-business.ru.md?plain=1#L103-L117) · [EN](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/guides/aiskillab/ai-pilot-for-small-business.en.md?plain=1#L103-L117)
- Проверка и права / Verification and permissions — [RU](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/guides/aiskillab/ai-pilot-for-small-business.ru.md?plain=1#L32-L36) · [EN](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/guides/aiskillab/ai-pilot-for-small-business.en.md?plain=1#L32-L36)
- Владелец и остановка / Ownership and stop rule — [RU](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/guides/aiskillab/ai-pilot-for-small-business.ru.md?plain=1#L84-L87) · [EN](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/guides/aiskillab/ai-pilot-for-small-business.en.md?plain=1#L84-L87)
- Start — [RU / EN](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/components/workshop/WorkshopStart.tsx#L17-L24) · [Список и форма / List and form](https://github.com/bitmaster162/ai-skill-lab/blob/4cc0b1a79d28d3d7059c108ea068eb2284eb5971/components/workshop/WorkshopStart.tsx#L35-L37)
