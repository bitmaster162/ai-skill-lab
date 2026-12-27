# Проверяем правку CSS / Checking a CSS change

**RU.** На учебной странице есть текстовая метка `.tag` размером 16 px с обычным начертанием. A — файл из старого снимка, B — его копия в рабочей папке, C — новая редакция в репозитории. Коллега утверждает, что в B изменился цвет, а C уже исправила контраст на странице. Проверьте обе части утверждения.

**EN.** A practice page has a `.tag` text label in regular 16 px type. A is an older snapshot, B is a working copy of A, and C is the new revision in the repository. A teammate says the color changed in B and C has already fixed the contrast on the page. Check both claims.

## Три учебных файла / Three sample files

Каждый файл содержит только указанную строку в UTF-8 без BOM и одно окончание строки. Пробелов в файлах нет. / Each file contains just the text shown in UTF-8 without a BOM, followed by one line ending. There are no spaces in the files.

| Файл / File | CSS | Последние байты / Final bytes |
|---|---|---|
| A | `.tag{color:#777777;background:#fff}` | LF `0A` |
| B | `.tag{color:#777777;background:#fff}` | CRLF `0D 0A` |
| C | `.tag{color:#767676;background:#fff}` | CRLF `0D 0A` |

## Задание

1. Посчитайте байты. Какие два файла одной длины? У каких совпадают правила после приведения окончаний строк к LF?
2. Проверьте, что именно изменилось в каждой паре A → B и B → C. Что запишете, чтобы позже найти исходную и новую редакции?
3. Для непрозрачных цветов на сплошном белом фоне сравните каждую пару цветов с порогом WCAG 2.2 AA для обычного текста, 4,5:1. Не округляйте до сравнения.
4. Метка находится внутри `.panel`. В том же слое стилей есть ещё правило `.panel .tag{color:#777777}`. Других переопределений нет. Какой цвет победит? Что проверить в браузере до вывода об исправлении?

## Exercise

1. Count the bytes. Which two files have the same length? Which have identical rules after converting line endings to LF?
2. Identify the change in A → B and B → C. What would you record so you could retrieve the old and new revisions later?
3. For opaque colors on solid white, compare each color pair with the WCAG 2.2 AA threshold for normal text, 4.5:1. Compare before rounding.
4. The label is inside `.panel`. The same style layer also contains `.panel .tag{color:#777777}`. Assume no other overrides. Which color wins? What would you check in a browser before reporting a fix?

<details>
<summary>Самопроверка / Answer key</summary>

### Байты и цвет / Bytes and color

| Файл / File | Байты / Bytes | Контраст по правилу `.tag` / Contrast from `.tag` alone | Порог / Threshold |
|---|---:|---:|---|
| A | 36 | ≈ 4.4781:1 | Ниже / Below |
| B | 37 | ≈ 4.4781:1 | Ниже / Below |
| C | 37 | ≈ 4.5422:1 | Выше / Above |

**SHA-256 исходных байтов / SHA-256 of the original bytes**

```text
A  e1d3c66b60ebf49822f0d237427109ef8c2eab694eb02b8a5e1ebbde95725a84
B  903ace4abd0fe552dcd836ce13c31feab19f498f83987694d6ed0adea345f3cd
C  f1810974cd386ba76ce7d408696a2d74473147cc32fab3e2663738a52ceea875
```

**RU.** В A → B добавился один байт CR. Хеши различаются, но при разборе CSS пара CRLF превращается в LF. В B → C три цифры `7` заменены на `6`. Длина та же, а значение `color` изменилось. Сначала сравните исходные байты. Нормализуйте только копии для второго сравнения.

**EN.** A → B adds one CR byte. The hashes differ, but CSS preprocessing converts CRLF to LF. In B → C, three `7` digits become `6`. This changes `color` and preserves the length. Compare the original bytes first. Normalize only copies for the second comparison.

### Проверка расчёта / Checking the calculation

**RU.** Для этих двух оттенков серого все каналы sRGB равны. Возьмите `v = 119/255` для `#777777` или `118/255` для `#767676`. Оба значения выше 0,04045. Относительная яркость `L = ((v + 0.055) / 1.055)^2.4`. На белом фоне контраст равен `1.05 / (L + 0.05)`. Округление 4,4781 до 4,5 дало бы ложный зачёт.

**EN.** For these two grays the sRGB channels are equal. Use `v = 119/255` for `#777777` or `118/255` for `#767676`. Both exceed 0.04045. Relative luminance is `L = ((v + 0.055) / 1.055)^2.4`. Against white, contrast is `1.05 / (L + 0.05)`. Rounding 4.4781 to 4.5 would give a false pass.

**RU.** Внутри панели более специфичное правило `.panel .tag` возвращает `#777777`. В этом примере метка остаётся ниже порога даже с файлом C. Для реальной страницы проверьте загруженную редакцию, выбранный элемент, победившее правило, итоговый цвет текста и фон с учётом прозрачности. Повторите для нужных тем и состояний. Зафиксируйте браузер и результат. Без такой проверки результат для страницы остаётся неизвестным.

**EN.** Inside the panel, the more specific `.panel .tag` restores `#777777`. In this example the label stays below the threshold even with file C. On a real page, check the loaded revision, selected element, winning rule, final text color and background including opacity. Repeat for the relevant themes and states. Record the browser and result. Until then the page result is unknown.

</details>

## Как сохранить доказательство / Keeping a record

**RU.** Для старой и новой редакций отдельно запишите репозиторий, полный идентификатор коммита, путь в этом коммите, идентификатор объекта Git, число байтов и SHA-256 файла. Укажите, откуда взяты байты. Git может менять окончания строк при извлечении. Для рабочей копии сохраните её собственный хеш и ссылку на исходную редакцию. Если известен только путь, а ревизия не подтверждена, оставьте версию неизвестной. Старый отчёт о контрасте не переносите на новую редакцию без проверки.

**EN.** For each revision record the repository, full commit ID, path at that commit, Git object ID, byte count and file SHA-256. Note where the bytes came from. Git can convert line endings on checkout. Keep the working copy’s own digest and its link to the source revision. If you only know the path, mark the revision as unknown. Recheck contrast before applying an older report to a new revision.

## Официальные источники / Official references

- Git · [Commit and path](https://git-scm.com/docs/gitrevisions) · [Line endings](https://git-scm.com/docs/gitattributes)
- W3C · [CSS input preprocessing](https://www.w3.org/TR/css-syntax-3/#input-preprocessing) · [Cascade and specificity](https://www.w3.org/TR/css-cascade-5/#cascade-sort)
- W3C · [Relative luminance](https://www.w3.org/TR/WCAG22/#dfn-relative-luminance) · [Contrast ratio](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio) · [WCAG 2.2, 1.4.3 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
