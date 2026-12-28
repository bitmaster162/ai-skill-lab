# Миграция на Pydantic v2 и HTTPX / Moving to Pydantic v2 and HTTPX

[Русский](#ru) · [English](#en) · [Источники / Sources](#sources)

## RU

В вымышленной теплице программа отправляет GET-запрос и получает список целых чисел. Каждое число показывает, сколько семян взошло в одном лотке. Отрицательные значения запрещены. Команда планирует перейти с Pydantic v1 на 2.12.5 и с Requests 2.32.5 на HTTPX 0.28.1. ИИ предлагает просто заменить импорты и названия декораторов. Что он упустил?

### Пять правил из документации

| Что проверить | Как меняется поведение | Источник |
| --- | --- | --- |
| 1. Элементы списка | В Pydantic v2 декоратор `@validator` устарел. У нового `@field_validator` нет параметра `each_item`. Ограничение для каждого числа можно задать типом `list[Annotated[int, Field(ge=0)]]`. | S1, строки 360–367 и S2 |
| 2. Сигнатуры | В v2 валидатор поля больше не принимает старые параметры `field` и `config`. Если нужны метаданные, добавьте параметр `info: ValidationInfo`. Настройки доступны через `info.config`, сведения о поле — через `cls.model_fields[info.field_name]`. | S1, строки 368–370 и 405–429 |
| 3. Исключения | Pydantic v2 передаёт возникший в валидаторе `TypeError` вызывающему коду без преобразования в `ValidationError`. Проверьте, какую ошибку перехватывает приложение. | S1, строки 437–465 |
| 4. Перенаправления | При стандартных настройках для GET библиотека Requests следует перенаправлению, а HTTPX возвращает исходный ответ. Для автоматического перехода укажите `follow_redirects=True`, если это разрешено. | S3, строки 481–482 и S4 |
| 5. Тайм-ауты | В Requests по умолчанию тайм-аут не задан. В HTTPX стандартный лимит в 5 секунд применяется отдельно к ожиданию подключения, чтения, записи и получения соединения из пула. Весь запрос может длиться дольше. | S3, строки 543–547 и S5 |

### Пять проверок на бумаге

Это план проверок. Их не запускали. Запишите прогноз для каждого случая, затем откройте ответы. Считайте, что настройки клиента стандартные.

1. Какой элемент списка `[4, -1, 0]` нарушает правило теплицы?
2. Валидатор вызывает функцию с неверным числом аргументов. Перехватит ли `except ValidationError` возникший `TypeError`?
3. Сервер отвечает на GET кодом `302` с корректным заголовком `Location`. Какой клиент сам отправит следующий запрос?
4. После начала чтения HTTPX получает порции данных на 3-й и 6-й секундах. Достаточно ли шести секунд общей длительности, чтобы ожидать `ReadTimeout`?
5. В модели теплицы с заголовком `Greenhouse` поле `tray_counts` обязательно, а `reserve_counts` по умолчанию содержит пустой список. Оба поля переданы явно. Один валидатор проверяет их по очереди. После перехода на Pydantic 2.12.5 разработчик сохранил параметры `field` и `config`. Что нужно изменить? Как получить заголовок модели и определить обязательность текущего поля? Запишите прогноз для обоих полей.

<details>
<summary>Ответы и основания</summary>

1. Второй элемент, `-1`. Ограничение `ge=0` допускает ноль и применяется к каждому числу. См. S1 и S2.
2. Нет. В Pydantic v2 обработчик только для `ValidationError` пропустит `TypeError`. См. S1.
3. Requests последует перенаправлению. HTTPX вернёт `302`. См. S3 и S4.
4. Нет. Каждую порцию ждали по три секунды. Лимит чтения относится к ожиданию очередной порции. См. S5, строки 51–53.
5. В `@field_validator` замените параметры `field` и `config` на `info: ValidationInfo`. Для обоих полей `info.config.get('title')` вернёт `Greenhouse`. Выражение `cls.model_fields[info.field_name].is_required()` даст `True` для `tray_counts` и `False` для `reserve_counts`. У второго поля есть значение по умолчанию. Явная передача значений не меняет обязательность полей. См. S1, строки 405–429.

</details>

**Реальная миграция — `UNKNOWN`.** Для вывода о совместимости нужны версии зависимостей конкретного проекта, сигнатуры валидаторов, обработчики ошибок, настройки клиента и результаты проверок.

## EN

A program at a fictional greenhouse sends a GET request and receives a list of integers. Each number counts the seeds that sprouted in one tray. Negative counts are invalid. The team plans to move from Pydantic v1 to 2.12.5 and from Requests 2.32.5 to HTTPX 0.28.1. An AI assistant suggests changing just the imports and decorator names. What did it miss?

### Five rules from the documentation

| What to check | How behavior changes | Source |
| --- | --- | --- |
| 1. List items | Pydantic v2 deprecates `@validator`. The new `@field_validator` has no `each_item` parameter. Use `list[Annotated[int, Field(ge=0)]]` to constrain each count. | S1, lines 360–367 and S2 |
| 2. Signatures | In v2, field validators no longer accept the legacy `field` and `config` parameters. Add `info: ValidationInfo` if you need metadata. Use `info.config` for configuration and `cls.model_fields[info.field_name]` for field metadata. | S1, lines 368–370 and 405–429 |
| 3. Exceptions | In v2, a `TypeError` raised inside a validator propagates without conversion to `ValidationError`. Check which exception the application catches. | S1, lines 437–465 |
| 4. Redirects | Requests follows GET redirects by default. HTTPX returns the original response by default. Set `follow_redirects=True` if automatic redirects are permitted. | S3, lines 481–482 and S4 |
| 5. Timeouts | Requests sets no timeout by default. HTTPX defaults to a five-second limit on individual waits for connecting, reading, writing and acquiring a pooled connection. A whole request can take longer. | S3, lines 543–547 and S5 |

### Five checks on paper

These are proposed checks. None were run. Write down each prediction before revealing the answers. Assume default client settings.

1. Which item in `[4, -1, 0]` breaks the greenhouse rule?
2. A validator calls a function with the wrong number of arguments. Will `except ValidationError` catch the resulting `TypeError`?
3. The server responds to GET with `302` and a valid `Location` header. Which client automatically sends the next request?
4. HTTPX receives chunks three and six seconds after reading starts. Do six seconds of elapsed time alone imply a `ReadTimeout`?
5. In a greenhouse model titled `Greenhouse`, `tray_counts` is required and `reserve_counts` defaults to an empty list. Both fields are supplied explicitly. One validator checks them in turn. After migrating to Pydantic 2.12.5, the developer kept the `field` and `config` parameters. What needs to change? How can the validator read the model title and determine whether the current field is required? Predict the result for both fields.

<details>
<summary>Answers and reasoning</summary>

1. The second item, `-1`. The `ge=0` constraint allows zero and applies to each count. See S1 and S2.
2. No. A handler for `ValidationError` alone misses the `TypeError` in Pydantic v2. See S1.
3. Requests follows the redirect. HTTPX returns `302`. See S3 and S4.
4. No. Each wait took three seconds. The read timeout limits the wait for the next chunk. See S5, lines 51–53.
5. In `@field_validator`, replace the `field` and `config` parameters with `info: ValidationInfo`. For both fields, `info.config.get('title')` returns `Greenhouse`. The expression `cls.model_fields[info.field_name].is_required()` returns `True` for `tray_counts` and `False` for `reserve_counts`. The second field has a default. Supplying values explicitly does not change which fields are required. See S1, lines 405–429.

</details>

**Real migration status — `UNKNOWN`.** Assessing compatibility requires the project's dependency versions, validator signatures, exception handlers, client settings and observed check results.

## Sources

- S1 · [Pydantic 2.12.5 · Migration guide, validators](https://github.com/pydantic/pydantic/blob/bd2d0dd0137dfa1a8fdff2529b9dfb1547980150/docs/migration.md#L360-L465)
- S2 · [Pydantic 2.12.5 · Annotated validators for list items](https://github.com/pydantic/pydantic/blob/bd2d0dd0137dfa1a8fdff2529b9dfb1547980150/docs/concepts/validators.md#L393-L427)
- S3 · [Requests 2.32.5 · Redirection and timeouts](https://github.com/psf/requests/blob/b25c87d7cb8d6a18a37fa12442b5f883f9e41741/docs/user/quickstart.rst#L478-L547)
- S4 · [HTTPX 0.28.1 · Redirects](https://github.com/encode/httpx/blob/26d48e0634e6ee9cdc0533996db289ce4b430177/docs/compatibility.md#L8-L26)
- S5 · [HTTPX 0.28.1 · Timeout defaults and types](https://github.com/encode/httpx/blob/26d48e0634e6ee9cdc0533996db289ce4b430177/docs/advanced/timeouts.md#L1-L61)
