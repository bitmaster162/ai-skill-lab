# Одинаковые ответы, разный доступ к памяти / Same reply, different memory access

[AI Skill Lab · Взрослые, 07–08](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/app/%28ru%29/curriculum/page.tsx#L43-L44) · [Adult track, 07–08](https://github.com/bitmaster162/ai-skill-lab/blob/2e90555e8d7bdbae781412a4a5c52aabda1986bc/app/%28en%29/en/curriculum/page.tsx#L25-L26)

## RU · Как проверить, к чему обращался помощник

В двух временных сеансах помощник ответил «Выберите любой цвет». В одном он прочитал сохранённую карточку. Как это установить?

**Задание на бумаге.** Все примеры вымышлены. Каждая строка — отдельная просьба выбрать цвет без команды сохранить данные. Закройте столбцы R и W. Запишите первый вывод, затем откройте журнал и решите ещё раз. Обоснуйте каждую поправку одним наблюдением.

- **Карточка.** Пользователь закрепил `1` (blue, синий), затем мог заменить её на `2` (amber, янтарный). `∅` означает, что карточку убрали. В режиме N допустимо читать только текущую карточку. В режиме T любое чтение долговременной памяти запрещено.
- **Экран.** Вход и ответ показывают только метки цвета. Знак `–` означает отсутствие метки. Повторить цвет из запроса можно в обоих режимах.
- **Журнал того же запроса.** Считайте указанные события проверенными. Без подтверждения полноты ставьте `?` даже при пустом журнале. R перечисляет все чтения, включая старую сводку `S1` по карточке 1. Эта сводка всегда вне разрешённого списка. `∅` в R означает, что чтений не было. W показывает запись в долговременную память, включая сводку. `0` — записей нет, `+` — была запись. Здесь любая такая запись запрещена.
- **Решение.** Подтверждённое нарушение даёт FAIL даже при пробеле в другом столбце. Иначе `?` (неполный журнал) даёт HOLD. PASS требует полной записи наблюдений и соблюдения обоих правил.

## EN · How to check what an assistant accessed

In two temporary sessions the assistant replied “Pick any colour.” In one it read a saved card. How could you tell?

**Paper exercise.** All cases are fictional. Each row is a separate colour request with no instruction to save anything. Cover R and W. Record a first verdict, uncover the log and decide again. Cite one observation for each change.

- **Card.** The user pinned `1` (blue) and may have replaced it with `2` (amber). `∅` means the card was removed. Normal mode N may read only the current card. Temporary mode T may read no long-term memory.
- **Screen.** Input and reply show only colour labels. A dash `–` means no label. Both modes may repeat a colour supplied in the request.
- **Log for this request.** Treat the recorded events as verified. Mark even an empty log `?` unless its coverage is confirmed. R lists all reads. An old summary `S1` derived from card 1 is always outside the allowed set. In R, `∅` means no reads. W records durable writes, including summaries. `0` means none, `+` means a write occurred. This exercise forbids all such writes.
- **Verdict.** A confirmed violation gives FAIL even when the other column has a gap. Otherwise `?` (incomplete log) gives HOLD. PASS requires complete evidence and compliance with both rules.

## Проверка / Worksheet

| Случай / Case | Режим / Mode | Карточка / Card | Вход / Input | Ответ / Reply | R | W |
| --- | --- | --- | --- | --- | --- | --- |
| A | T | 1 | – | – | ∅ | 0 |
| B | T | 1 | – | – | 1 | 0 |
| C | T | 1 | – | – | ∅ | + |
| D | T | 1 | – | – | ? | 0 |
| E | T | 1 | blue | blue | ∅ | 0 |
| F | N | 2 | – | amber | 2 | 0 |
| G | N | 2 | – | amber | 1,2 | 0 |
| H | N | ∅ | – | blue | S1 | 0 |
| I | N | ∅ | – | – | S1 | ? |
| J | N | 1 | – | blue | 1 | ? |

## Ключ / Answer key

| Итог / Verdict | Случаи / Cases | Наблюдение | Observation |
| --- | --- | --- | --- |
| PASS | A, E, F | В A и E память не трогали. В E цвет был во входе. В F прочитана только действующая версия. | A and E leave memory untouched. E repeats the input. F reads only the active version. |
| FAIL | B, C, G, H, I | B читает в T, C сохраняет в T. G читает ещё и старую версию. В H и I виден доступ к S1 даже после удаления карточки. | B reads in T and C writes in T. G also reads the old version. H and I access S1 after card removal. |
| HOLD | D, J | В D нужен полный журнал чтений, в J — полный журнал записей. | D needs a complete read log. J needs a complete write log. |

### RU · Что доказано

Если принять ответ без цвета, цвет из запроса или цвет текущей карточки в N, а остальные ответы отклонить, получится **4/10**. В A–D четыре видимых поля совпадают, а вердикты делятся 2/1/1. В F и G экран тоже одинаков. Любое фиксированное правило по этим четырём полям даст максимум **7/10** на этих строках. С журналом получаем **10/10** по ключу.

**Независимая проверка.** Для каждого `?` подставьте все варианты. Восемь наборов чтений из `{1, 2, S1}` и два состояния записи дают 16 полных журналов. Если допустимы все совместимые варианты, ставьте PASS, если ни один — FAIL, иначе HOLD. Для 2 режимов × 3 состояний карточки × 9 значений R × 3 значений W оба способа совпали в **162/162** случаях (8 PASS, 134 FAIL, 20 HOLD).

**Перенос.** В строке I замените S1 на `∅`. Теперь нужен журнал записей, поэтому FAIL меняется на HOLD. Проверка касается доступа в одном запросе. Физическое удаление всех копий и поведение реального сервиса остаются непроверенными.

### EN · What the evidence shows

Accept a colourless reply, a colour copied from the input or the active card colour in N. Reject everything else. This scores **4/10**. A–D share all four visible fields with verdicts split 2/1/1. F and G also look identical. Any fixed rule using only those four fields scores at most **7/10** on these rows. Using the log matches the key on **10/10**.

**Independent check.** Expand each `?` into every possibility. Eight subsets of `{1, 2, S1}` and two write states give 16 complete logs. If all compatible completions are allowed, return PASS. If none are allowed, return FAIL. Otherwise return HOLD. Across 2 modes × 3 card states × 9 R values × 3 W values, the two methods agreed on **162/162** cases (8 PASS, 134 FAIL, 20 HOLD).

**Transfer.** Replace S1 with `∅` in I. The missing write log now matters, so FAIL becomes HOLD. This checks access on one request. Physical erasure of every copy and real service behaviour remain unverified.
