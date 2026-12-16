# Report layout: Bangladesh Financial Inclusion Dashboard

This is the layout of the five pages as built. Screenshots of each page are in `screenshots/`.

## The pattern on every analysis page

Pages 1 to 4 share one layout:

| Area | Visual | Notes |
|---|---|---|
| Top row, left | 4 KPI cards | Bangladesh, 2024. Filter the cards to CountryName = Bangladesh and Year = 2024. |
| Top right | Text box | The page title, written as the finding (for example "Who is left out: women in Bangladesh trail men by 20 points on accounts"). |
| Left, large | Line chart | X: `DimYear[Year]`; Y: the page's main measure; Legend: `DimCountry[CountryName]`. Filter to Bangladesh, South Asia, Lower middle income and World. |
| Right, below the title | Bar chart | Y: `DimCountry[CountryName]`; X: the page's main measure. Filter Year = 2024 and GeoType = Country, so it shows the five South Asian countries. Sort descending. Bangladesh is the darker bar, set with `Bar Colour`. |

The line charts start in 2011 for account measures and in 2014 for mobile money and saving, because the survey has no earlier data for those.

## Page 1. Overview

| Visual | Fields |
|---|---|
| KPI cards | `Account %`, `Mobile Money %`, `Digital Payment %`, `Owns Phone %` |
| Line chart | `Account %` |
| Bar chart | `Account %` |

## Page 2. Mobile money

Title: "Mobile money: Bangladesh fell to 20.8% in 2024, as South Asia caught up"

| Visual | Fields |
|---|---|
| KPI cards | `Mobile Money Change (pts)`, `Mobile Money %`, `Digital Payment %`, `Merchant Payment %` |
| Line chart | `Mobile Money %` |
| Bar chart | `Mobile Money %` |

## Page 3. Who is left out

Title: "Who is left out: women in Bangladesh trail men by 20 points on accounts"

| Visual | Fields |
|---|---|
| KPI cards | `Account % Women`, `Account % Men`, `Gender Gap Account (pts)`, `Income Gap Account (pts)` |
| Line chart | `Gender Gap Account (pts)` |
| Bar chart | `Gender Gap Account (pts)` |

## Page 4. Savings and credit

Title: "Savings and credit: 70% borrowed, but only 20% saved and under 2% got a phone loan"

| Visual | Fields |
|---|---|
| KPI cards | `Saved %`, `Borrowed %`, `Mobile Loan %`, `Phone To Account Gap (pts)` |
| Line chart | `Saved %`. This chart has no World line, because the data has no world figure for saving. |
| Bar chart | `Saved %` |

## Page 5. Findings

A text page with no charts: the heading "What this means for a product team", five numbered findings, each with the number behind it, and a "Sources and method" note:

- Source: World Bank Global Findex Database 2025 (2024 survey), licensed CC BY 4.0.
- Figures are survey estimates for adults age 15+. Surveys ran in 2011, 2014, 2017, 2021 and 2024, so change is measured between survey waves.
- No bank or employer data is used.
