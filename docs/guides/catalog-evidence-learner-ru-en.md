# Практикум: доказательства в каталоге / Catalog evidence exercise

Учебный лист RU/EN · 15 минут / 15 minutes. Все записи вымышлены; не используйте их как реальные сведения о товарах. / All entries are fictional; do not treat them as real product information.

## RU — задача

Для каждой строки проверьте совпадение заявленного размера с источником и подтверждение конкретной редакции. READY допустим только при выполнении всех условий; иначе HOLD. Не додумывайте пропуски.

| ID | SKU / редакция | Заявлено, мм | Источник, мм | Одобрение |
|---|---|---:|---:|---|
| T01 | A/R1 | 20 | 20 | Есть |
| T02 | B/R1 | 30 | 30 | Есть |
| T03 | C/R1 | 40 | 40 | Есть |
| T04 | D/R1 | 50 | 55 | Есть |
| T05 | E/R1 | 60 | Не найден | Есть |
| T06 | E/R2 | 60 | 60 | Не подтверждено |

Ответ: ID, статус, точное основание, недостающее доказательство. Отдельно посчитайте строки, уникальные SKU, охват, READY и HOLD. Что случится, если обработаны только первые четыре строки? Объясните, почему завершение просмотра не равнозначно приёмке каталога.

## EN — task

For every row, verify the declared dimension against its source and approval for the exact revision. READY requires all conditions; otherwise HOLD. Do not invent missing evidence.

| ID | SKU / revision | Declared, mm | Source, mm | Approval |
|---|---|---:|---:|---|
| T01 | A/R1 | 20 | 20 | Confirmed |
| T02 | B/R1 | 30 | 30 | Confirmed |
| T03 | C/R1 | 40 | 40 | Confirmed |
| T04 | D/R1 | 50 | 55 | Confirmed |
| T05 | E/R1 | 60 | Missing | Confirmed |
| T06 | E/R2 | 60 | 60 | Unconfirmed |

Return row ID, status, specific reason and missing evidence. Count rows, unique SKUs, coverage, READY and HOLD separately. What happens if only the first four rows have been processed? Explain why finishing a review is not the same as accepting the catalog.

### Self-check / Самопроверка

- Are the row counts and unique SKU counts separately reported? / Разделены ли строки и уникальные SKU?
- Is evidence bound to each revision? / Связано ли доказательство с редакцией?
- Is coverage separated from acceptance? / Отличается ли охват от приёмки?
- Are uncertainty and missing evidence explicit? / Явно ли обозначены пробелы?

This is an educational synthetic exercise, not a production acceptance record. No real products, pricing, customer data or operational claims. / Это вымышленный учебный практикум, не производственная приёмка.
