# Сверка комплектов с ИИ / Reconcile kits with AI

20-minute adult practice. All identifiers and lists are fictional; no real inventory, messages, bookings, or changes are involved.

## RU · Задание участника

Учебные комплекты выданы: 01, 02, 03, 04. Журнал возврата: 01, 02, 02, 04. Составьте запрос к ИИ из пяти частей.

1. **Цель:** сверить выданные и возвращённые комплекты.
2. **Контекст:** два исходных списка; идентификаторы строковые, ведущие нули значимы; координатор отвечает за решение.
3. **Результат:** черновик таблицы подтверждённых возвратов, дублей, отсутствующих подтверждений и неизвестных ID. При отсутствии источника переход к ручной сверке.
4. **Проверка:** сопоставьте каждую строку с исходным списком; считайте уникальные ID отдельно от числа строк. При неизвестном ID или конфликте остановитесь.
5. **Проверка человеком:** координатор сверяет результат с обоими списками перед обновлением учёта. Никаких автоматических уведомлений или признания комплекта утраченным.

**Вопросы:** сколько строк возврата? Сколько уникальных выданных комплектов имеют запись возврата? Какой ID повторяется? Какой не подтверждён? Что делать, если появится 05?

## EN · Learner task

Issued training kits: 01, 02, 03, 04. Return log: 01, 02, 02, 04. Write a five-part AI prompt:

1. **Goal:** reconcile issued and returned kits.
2. **Context:** use both source lists; IDs are strings with significant leading zeroes; a coordinator owns decisions.
3. **Output:** draft confirmed returns, repeated entries, unconfirmed returns and unknown IDs; switch to manual review if a source is missing.
4. **Verify:** match each entry to the issue list, distinguish distinct IDs from row counts, and stop for unknown IDs or conflicting evidence.
5. **Human gate:** the coordinator compares both lists and approves any inventory update. Do not send automatic notifications or classify a kit as lost.

**Questions:** How many return rows? How many distinct issued kits have a return entry? Which ID repeats? Which lacks confirmation? What if 05 appears?

## Instructor key / Ключ преподавателя

| Контроль / Control | Ожидаемый вывод / Expected outcome |
|---|---|
| Return rows / Строки возврата | 4 |
| Unique issued IDs with return / Уникальные подтверждённые по списку | 3/4 = 75% (01, 02, 04) |
| Duplicate row / Повтор | 02, one extra row / одна лишняя строка |
| Unconfirmed return / Не подтверждён | 03, HOLD; not proven lost / потеря не доказана |
| Unknown ID 05 / Неизвестный ID 05 | STOP, manual investigation / ручная проверка |
| Missing issue list / Нет списка выдачи | HOLD, restore source / восстановить источник |
| Same ID, conflicting return evidence / Один ID, противоречивые свидетельства | HOLD conflict; do not silently merge / не объединять молча |

A correct answer explains the difference between evidence of return and a real-world inventory fact. Score 1 point for each correct control above, 1 for keeping original IDs unchanged, 1 for a manual fallback, and 1 for requiring human approval before a change. 10 points possible. The exercise is synthetic and does not establish savings, actual automation quality, or production readiness.
