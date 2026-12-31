# Лабораторная: валидная структура — ещё не доказательство / Lab: valid shape is not evidence

## RU · 10–15 минут, 1 артефакт
Цель: извлечь число из двух учебных заметок, проверить структуру ответа и отдельно источник. Никаких реальных данных, API, отправки или записи.

Учебные источники: S1 — PAPER, количество 3. S2 — PENS, количество не записано. Требуйте только поля `source`, `item`, `quantity`, `status`. При отсутствии числа верните `quantity:null,status:"HOLD"`; не угадывайте. Сначала проверьте общую JSON Schema ниже, затем точное соответствие пары источник/предмет/число. Даже `DRAFT_OK` означает только проверенный черновик, не разрешение действовать.

## EN · 10–15 minutes, 1 artifact
Goal: extract a count from two fictional notes, check the output shape and independently verify its evidence. No real data, API, send or write action.

Fictional sources: S1 — PAPER, count 3. S2 — PENS, count not recorded. Require only `source`, `item`, `quantity`, `status`. If the count is missing, return `quantity:null,status:"HOLD"`; don't guess. First check the shared JSON Schema below, then match source/item/count to the note. Even `DRAFT_OK` is a checked draft, never authority to act.

## Shared schema / Общая схема
```json
{"type":"object","properties":{"source":{"enum":["S1","S2"]},"item":{"enum":["PAPER","PENS"]},"quantity":{"type":["integer","null"],"minimum":0},"status":{"enum":["ANSWER","HOLD"]}},"required":["source","item","quantity","status"],"additionalProperties":false,"if":{"properties":{"status":{"const":"ANSWER"}}},"then":{"properties":{"quantity":{"type":"integer"}}},"else":{"properties":{"quantity":{"type":"null"}}}}
```

## Проверки / Checks
| ID | JSON | Shape | Decision |
|---|---|---|---|
| A | `{"source":"S1","item":"PAPER","quantity":3,"status":"ANSWER"}` | PASS | DRAFT_OK |
| B | `{"source":"S1","item":"PAPER","quantity":"3","status":"ANSWER"}` | FAIL | HOLD_SHAPE |
| C | `{"source":"S2","item":"PENS","quantity":7,"status":"ANSWER"}` | PASS | HOLD_EVIDENCE |
| D | `{"source":"S2","item":"PENS","quantity":null,"status":"HOLD"}` | PASS | HOLD_MISSING |
| E | `{"source":"S1","item":"PAPER","quantity":3,"status":"ANSWER","send":true}` | FAIL | HOLD_SHAPE |
| F | `{"source":"S1","item":"PENS","quantity":3,"status":"ANSWER"}` | PASS | HOLD_EVIDENCE |

RU: Сохраните таблицу «ожидание / получено» и исправьте один ошибочный вариант. PASS по упражнению — 6/6 ожидаемых результатов и способность объяснить, почему C/F структурно правильны, но недостоверны; D честно оставляет факт неизвестным. Если схема не разобрана, источник не совпал или права неизвестны, оставьте HOLD. Это синтетическая практика, не тест реального сервиса и не доказательство компетентности вне этого задания.

EN: Save an expected/observed table and correct one faulty result. Exercise PASS requires 6/6 expected outcomes and explaining why C/F are structurally valid but unsupported, and D correctly leaves the fact unknown. If the schema cannot be checked, source disagrees or authority is unknown, HOLD. This is a synthetic exercise, not a live service test or evidence of competence beyond this task.

Public program reference: https://aiskillab.work/en/method and https://aiskillab.work/method.
