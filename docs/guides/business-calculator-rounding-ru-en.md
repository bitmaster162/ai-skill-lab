# Калькулятор рабочего времени / Team time calculator

## Почему при умножении показанных часов на ставку получается другая сумма?

Знак `~` означает «примерно». Калькулятор умножает **неокруглённое** число часов на стоимость часа. На экране часы и сумма в долларах США округлены по отдельности.

Предположим, каждый из 12 сотрудников тратит на рутину 12 часов в неделю и может высвободить 35% этого времени. Для всей команды это в среднем **12 × 12 × (52 / 12) × 35% = 218,4 часа** в месяц.

- При ставке 80 USD в час расчёт даёт 218,4 × 80 = **17 472 USD** в месяц.
- Если взять с экрана 218 часов, получится 218 × 80 = **17 440 USD**.

Разница в 32 USD — это стоимость 24 минут, скрытых округлением. Для сверки округляйте только итоговую сумму.

**Это оценка стоимости высвобождаемого времени.** Чтобы узнать фактическую экономию, сравните расходы при одинаковом объёме и качестве работы с учётом внедрения, сервисов и проверки.

## Why do I get a different total when I multiply the displayed hours by the hourly rate?

The `~` symbol means “approximately.” The calculator multiplies the **unrounded** hours by the hourly rate. It rounds the hours and the US dollar amount separately for display.

Suppose 12 people each spend 12 hours a week on routine work and could free up 35% of that time. The monthly average is **12 × 12 × (52 / 12) × 35% = 218.4 hours**.

- At USD 80 per hour, the calculator uses 218.4 × 80 = **USD 17,472** per month.
- Using the displayed 218 hours gives 218 × 80 = **USD 17,440**.

The USD 32 difference is the value of the 24 minutes hidden by rounding. To check the calculation, round only the final amount.

**The total estimates the value of time the team could free up.** To measure actual cash savings, compare expenses for the same volume and quality of work. Include setup, service and review costs.

[Формула и округление / Formula and rounding](../../components/BusinessValueCalculator.tsx#L58-L68)
