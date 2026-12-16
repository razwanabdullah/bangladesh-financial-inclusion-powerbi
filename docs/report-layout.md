# Report layout: Bangladesh Financial Inclusion Dashboard

Canvas: 16:9 (1280 × 720). Theme: `theme/findex-theme.json`.
Every page has the same top strip: page title on the left, and slicers for **Year** and **Country** on the right in one row.

Bangladesh is always the first series and always blue (#257DE0). In bar charts, colour Bangladesh blue and every other bar grey with the `Bar Colour` measure. Turn on data labels on line ends, because three of the theme colours are light on a white background.

---

## Page 1. Overview: "The phone is there, the account isn't"

**Question it answers:** how included is Bangladesh today, and is it moving forward?

| Visual | Fields | Notes |
|---|---|---|
| 4 KPI cards (top row) | `Account %`, `Mobile Money %`, `Digital Payment %`, `Owns Phone %` | Filter the page to Bangladesh and 2024. Under the first card, a small card with `Change Label`. |
| Line chart (left, large) | X: `DimYear[Year]`; Y: `Account %`; Legend: `DimCountry[CountryName]` | Filter to Bangladesh, South Asia, Lower middle income, World. Markers on, data labels on the last point only. |
| Bar chart (right) | Y: `DimCountry[CountryName]`; X: `Account %` | Filter Year = 2024, GeoType = Country. Sort descending. Bar colour from `Bar Colour`. |
| Text box (bottom) | Dynamic title `Overview Title` in a card | One line: what changed since 2021. |

## Page 2. Mobile money and digital payments

**Question it answers:** how much of the inclusion runs on mobile money, and is it turning into everyday payments?

| Visual | Fields | Notes |
|---|---|---|
| Line chart | X: Year; Y: `Mobile Money %`; Legend: CountryName | Countries only. Bangladesh led South Asia in 2017 and 2021; show how 2024 compares. |
| Clustered bar | Y: `DimIndicator[ShortLabel]`; X: `Value %`; Legend: CountryName | Filter Theme = "2 Digital payments", Segment = "All adults", Year = 2024, Country = Bangladesh + South Asia. |
| 2 cards | `Merchant Payment %`, `Mobile Money Change (pts)` | Bangladesh, 2024. |

## Page 3. Who is left out

**Question it answers:** which groups are furthest from an account, and are the gaps closing?

| Visual | Fields | Notes |
|---|---|---|
| Clustered column | X: Year; Y: `Account % Women`, `Account % Men` | Bangladesh. Two series only, so a legend plus labels. |
| Line chart | X: Year; Y: `Gender Gap Account (pts)`; Legend: CountryName | Countries only. Zero line on. |
| Matrix | Rows: `DimIndicator[Segment]`; Columns: `DimCountry[CountryName]`; Values: `Value %` | Filter ShortLabel = "Any account", Year = 2024. Sort rows by SegmentSort. Conditional formatting: background colour scale, one hue light to dark. |
| 2 cards | `Income Gap Account (pts)`, `Gender Gap Digital Payment (pts)` | Bangladesh, 2024. |

## Page 4. Savings, credit and barriers

**Question it answers:** how do people save and borrow, and what stops the unbanked from opening an account?

| Visual | Fields | Notes |
|---|---|---|
| Clustered bar | Y: ShortLabel; X: `Value %`; Legend: CountryName | Theme = "3 Savings and credit", Segment = "All adults", Year = 2024, Bangladesh + South Asia. |
| Bar chart | Y: ShortLabel; X: `Value %` | Theme = "4 Barriers: no account", Bangladesh, 2024. Sort descending. Title: "Why adults without an account say they don't have one". |
| Bar chart | Y: ShortLabel; X: `Value %`; Legend: CountryName | Theme = "5 Barriers: no mobile money", 2024. Only Bangladesh and Pakistan have this data. |
| Card | `Phone To Account Gap (pts)` | Bangladesh, 2024. Label: "adults with a phone but no account (pts)". |

## Page 5. What this means for a product team

A text page, no charts. Three or four short findings, each with the number behind it, then a "Sources and method" box:

- Source: World Bank Global Findex Database (2025 edition, 2024 survey), licensed CC BY 4.0.
- Figures are survey estimates for adults age 15+. Surveys ran in 2011, 2014, 2017, 2021 and 2024, so change is measured between survey waves.
- Barrier questions are asked of adults without an account, but the indicators are expressed as a share of all adults, so they don't add up to 100%.
- No bank or employer data is used.

---

## Interactions

- Edit interactions so the Year slicer doesn't filter the line charts (they always show all years).
- Tooltips: add `Change Label` and `Gap To South Asia (pts)` to the line chart tooltips.
- Optional: a bookmark button on Page 3 that switches between gender and income views.
