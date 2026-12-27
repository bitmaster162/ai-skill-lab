# Фишки уже в лотке? / Are the tokens in the tray?

## Лист участника / Participant worksheet

**Только для взрослых / Adults only**

В этой вымышленной настольной игре конверт содержит задание положить фишки в лоток. Что доказывают бумажные записи?

In this fictional tabletop game an envelope gives instructions to put tokens in a tray. What do the paper records prove?

Строки независимы. Берите только карточку своей строки. Ничего подписывать или выполнять не нужно. Открытый ключ посмотрите после решения.

Use only the card in each independent row. No signing or action is needed. Read the public key after solving the tasks.

## Правила / Rules

Подпись охватывает уникальный ID конверта, лоток и количество в исходном виде. Ответная карточка лежит отдельно.

The signature covers the original envelope ID, tray and quantity. Each ID is unique. The reply card is separate.

Идите по порядку S → P → B → E до первого результата, отличного от `+`.

Follow S → P → B → E. Stop at the first result other than `+`.

- `+` Пройдено / Passed
- `×` Не пройдено / Failed
- `?` Не хватает свидетельств / Insufficient evidence
- `—` Стадию пропустили / Stage not assessed

Во входных данных «—» означает пропуск. Различайте ID и стадии по столбцам.

In the input, “—” means absent. Columns distinguish IDs from stages.

### S. Источник и исходные байты / Source and original bytes

Результат проверки подписи уже дан. / The signature check result is supplied.

- V → `+`. Подтверждены источник и неизменность исходных байтов подписанной части. / The stated source and unchanged original bytes of the signed part are confirmed.
- F → ×. Проверка не пройдена. Причина неизвестна. / The check failed. Its cause is unknown.
- ? → ?. Заключения нет. / No conclusion is available.

### P. Формат / Format

Нужны ровно одна запись лотка (одна заглавная латинская буква A–Z) и ровно одна запись количества (одна цифра 0–9).

Require exactly one tray entry (one uppercase letter A–Z) and one quantity entry (one digit 0–9).

Запятая разделяет повторные записи. Повтор запрещён даже при равных значениях.

Commas separate repeated entries. Even identical repeats fail.

### B. Правила лотков / Tray rules

- M — от 1 до 3 фишек включительно. / From 1 to 3 tokens inclusive.
- N — от 1 до 5 фишек включительно. / From 1 to 5 tokens inclusive.

Другие сочетания запрещены. / No other combination is allowed.

### E. Свидетельство выполнения / Evidence of completion

В этой игре карточки надёжны только как свидетельство указанного на них события. После отметки идут ID, лоток и количество.

For this game, a reply card reliably records only the event it describes. Each mark is followed by ID, tray and quantity.

- SET — отметка о выкладке фишек. / Records token placement.
- SEEN — только получение конверта. / Records receipt only.

Только если вы дошли до E, ставьте `+` только для SET с совпадением всех трёх полей, иначе `?`. Карточка не отменяет предыдущих проверок.

At E, only SET with all three fields matching earns `+`. Otherwise mark `?`. A card cannot override earlier checks.

## 1. Четыре стадии / Four stages

| ID | Подпись / Signature | Лоток / Tray | Количество / Quantity | Отдельная карточка / Separate card |
|---|---|---|---|---|
| A | V | M | 3 | SET A M 3 |
| B | V | N | 5 | SEEN B N 5 |
| C | V | M | 2,3 | SET C M 2 |
| D | V | M | III | — |
| E | V | N | 6 | SET E N 6 |
| F | V | P | 3 | — |
| G | F | M | 1 | SET G M 1 |
| H | ? | N | 1 | — |
| I | V | N | 4 | SET I N 3 |
| J | V | M | 1 | — |
| K | V | N | 2 | SET K N 2 |
| L | V | N | 2,2 | SET L N 2 |
| M | V | M | 0 | — |
| N | V | — | 1 | — |

**1.1.** Для A–N заполните S, P, B, E. Кратко обоснуйте каждую строку.

Fill in S, P, B, E for A–N. Briefly justify each row.

`________________`

**1.2.** Что доказывает V о содержании и выполнении? Чем различаются G и H?

What does V prove about content and completion? How do G and H differ?

`________________`

**1.3.** Сравните формат C и L, затем D и N.

Compare the formats of C and L, then D and N.

`________________`

**1.4.** На примерах E, F и M объясните разницу между форматом и правилами лотков.

Use E, F and M to explain how format differs from tray rules.

`________________`

## 2. Подсчёт / Counting

Только для A–N делите число `+` на число проверок данной стадии. Включайте `?` в знаменатель, исключайте `—`.

Use A–N only. Divide passes by rows assessed at each stage. Include `?` in the denominator and exclude `—`.

**2.1.** Найдите все четыре доли. Покажите числители и знаменатели.

Find all four fractions. Show numerators and denominators.

`________________`

**2.2.** Для каких ID подтверждено выполнение? Сравните их доли среди всех 14 и среди прошедших B.

Which IDs have confirmed completion? Compare their shares among all 14 and among those passing B.

`________________`

**2.3.** Назовите все ID с отметкой SET. Сколько осталось без `+` на E? Разнесите их по первой остановке, каждый ID один раз.

List all IDs with SET. How many lack a pass at E? Group them by first stopping stage, counting each ID once.

`________________`

**2.4.** Чего не хватает в B, I и J? Доказано ли отсутствие действия?

What is missing in B, I and J? Is non-completion proven?

`________________`

## 3. Другие конверты / Other envelopes

Решите отдельно от A–N. / Keep these cases separate from A–N.

| ID | Подпись / Signature | Лоток / Tray | Количество / Quantity | Отдельная карточка / Separate card |
|---|---|---|---|---|
| R | V | M | 2 | SEEN R M 2 |
| S | V | M | 2 | SET R M 2 |
| T | V | M | 2 | SET T M 2 |
| U | V | M | 4 | SET U M 4 |

**3.1.** Запишите результаты S, P, B, E для R–U с краткими причинами.

Record S, P, B, E for R–U with brief reasons.

`________________`

**3.2.** Почему в R, S и T мало сверить только лоток и количество?

Why is matching the tray and quantity alone insufficient for R, S and T?

`________________`

**3.3.** Какая гипотетическая карточка подтвердила бы выполнение в S? Обоснуйте все поля.

Which hypothetical card would confirm completion in S? Justify all fields.

`________________`

**3.4.** Поможет ли одна лишь другая карточка в U? Укажите стадию и причину.

Could a different card alone help in U? Give the decisive stage and reason.

`________________`

**Дополнительная проверка без баллов / Ungraded check**

Для каждой строки V–Y запишите результаты S, P, B и E. Какое правило определяет остановку? Разберите эти четыре случая отдельно от A–N и R–U. В исходные подсчёты они не входят.

For each row V–Y, record S, P, B and E. Which rule determines where to stop? Keep these four cases separate from A–N and R–U. Exclude them from the original counts.

| ID | Подпись / Signature | Лоток / Tray | Количество / Quantity | Отдельная карточка / Separate card |
|---|---|---|---|---|
| V | V | M | 2 | SET V N 2 |
| W | V | N | 0 | SET W N 0 |
| X | V | `m` | 2 | — |
| Y | V | M | `02` | — |
