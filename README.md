# Bangladesh Financial Inclusion Dashboard (Power BI)

**82% of adults in Bangladesh own a mobile phone, but only 43% have an account.** This Power BI report digs into that gap with World Bank Global Findex data: who has an account, who is left out, how people pay, save and borrow, and how Bangladesh compares with India, Pakistan, Nepal, Sri Lanka and regional benchmarks across five surveys from 2011 to 2024.

It's built the way a product team would use it: each page answers one question, and the last page turns the numbers into product decisions for reaching adults without an account.

**At a glance**

| | |
|---|---|
| **Tools** | Power BI Desktop, Power Query, DAX, Python |
| **Data** | World Bank Global Findex 2025 (CC BY 4.0), 953 data points, 8 economies, 5 survey waves |
| **Model** | Star schema: 1 fact table, 3 dimensions |
| **Measures** | 32 DAX measures: inclusion gaps, change between survey waves, gap to South Asia, rank, dynamic titles |
| **Pages** | Overview, mobile money and payments, who is left out, savings and credit, product takeaways |

![Overview page of the Power BI report](screenshots/powerbi-overview.png)

*The Overview page in Power BI Desktop: headline figures for Bangladesh in 2024, account ownership since 2011 against South Asia, lower middle income countries and the world, and the 2024 country comparison.*

### The other four pages

![Mobile money page](screenshots/powerbi-mobile-money.png)

*Mobile money: Bangladesh fell to 20.8% of adults in 2024 (down 8.2 points), as South Asia caught up. Cards for mobile money, digital payments and merchant payments; the trend against South Asia, lower middle income countries and the world; and the 2024 country ranking, where India now leads.*

![Who is left out page](screenshots/powerbi-who-is-left-out.png)

*Who is left out: 33.3% of women and 53.5% of men have an account, a 20.2-point gender gap, with a 12.6-point gap between richer and poorer adults. Of the five South Asian countries in the report, only Pakistan has a wider gender gap.*

![Savings and credit page](screenshots/powerbi-savings-credit.png)

*Savings and credit: 70.3% of adults borrowed in the past year, but only 20.4% saved and 1.7% got a loan through their phone. Bangladesh has the lowest saving rate of the five South Asian countries.*

![Findings page](screenshots/powerbi-findings.png)

*Findings: five takeaways for a product team, with sources and method.*

## Key findings (2024 survey, adults age 15+)

- **Account ownership fell.** 43.3% of adults in Bangladesh had an account in 2024, down from 52.8% in 2021 (-9.5 points). Over the same period South Asia rose from 68.0% to 77.6%, so Bangladesh now sits 34 points below the regional average.
- **The phone is there, the account isn't.** 82.4% of adults own a mobile phone, so 39 points separate phone ownership from account ownership. That gap is the reachable market for a mobile-first product.
- **Mobile money shrank.** Mobile money accounts fell from 29.0% to 20.8% of adults. Bangladesh led South Asia on this in 2017 and 2021; in 2024 India (23.1%) passed it.
- **The gender gap held.** 53.5% of men and 33.3% of women had an account, a 20.2-point gap (19.4 points in 2021). For digital payments the gap is 21.4 points.
- **Payments haven't become everyday.** Only 2.8% of adults made a digital merchant payment, unchanged since 2021.
- **People borrow, but not digitally.** 70.3% borrowed money in the past year, but only 1.7% received a loan by mobile phone.
- **Money is the main stated barrier.** 54.7% of adults said not having enough money was a reason they had no account.

The survey records what changed, not why. The report doesn't attribute causes.

## Pages

Each analysis page has four KPI cards for Bangladesh in 2024, a trend line against South Asia, lower middle income countries and the world, and a 2024 bar chart of the five South Asian countries with Bangladesh highlighted. The savings page has no world line, because the data has no world figure for saving.

1. **Overview:** account ownership, mobile money, digital payments and phone ownership.
2. **Mobile money:** mobile money, change since 2021, digital payments and merchant payments.
3. **Who is left out:** account ownership for women and men, and the gender and income gaps.
4. **Savings and credit:** saving, borrowing, phone loans and the gap between phone and account ownership.
5. **Findings:** five takeaways for a product team, with sources and method.

## Web version

An interactive web version of the five report pages, built with D3.js from the same Findex data, runs on my website: [live demo](https://razwanabdullah.github.io/projects/bangladesh-financial-inclusion-dashboard/). The page is in [`web/index.html`](web/index.html) and works without Power BI.

## Data model

A star schema with one fact table and three dimensions:

```
DimCountry (8 rows)      DimYear (5 rows)
        \                   /
         FactFindex (953 rows: country x year x indicator)
                  |
          DimIndicator (48 rows: 30 indicators + demographic splits)
```

- `FactFindex`: CountryCode, Year, IndicatorID, Value (percent of adults 15+).
- `DimIndicator`: theme (Access, Digital payments, Savings and credit, Barriers), short label and segment (All adults, Women, Men, Poorest 40%, and so on).
- `DimCountry`: five countries plus South Asia, Lower middle income and World benchmarks.
- `DimYear`: survey year and Findex edition (the 2025 edition reports the 2024 survey).

32 DAX measures in `dax/measures.dax` cover headline shares, inclusion gaps in percentage points, change since the previous survey wave, the gap to South Asia, a country rank and dynamic titles.

## Repository

```
data/findex_long.csv        tidy extract from the World Bank API (953 rows)
data/model/*.csv            star schema tables loaded by Power BI
scripts/fetch_findex.py     downloads the extract from the World Bank API
scripts/make_star.py        builds the star schema from the extract
dax/measures.dax            every measure, commented
theme/findex-theme.json     report theme (colour-blind-checked palette)
docs/report-layout.md       page-by-page design
docs/build-guide.md         how to rebuild the report in Power BI Desktop
findex-bangladesh.pbix      the report
screenshots/                page images
```

To open the report, download `findex-bangladesh.pbix` and open it in Power BI Desktop. The data is saved inside the file, so it opens without the CSVs. To refresh it, point the four sources at your copy of `data/model/` in **Transform data > Data source settings**.

To refresh the data: `python scripts/fetch_findex.py data/findex_long.csv`, then `python scripts/make_star.py data/findex_long.csv data/model`

## Tech stack

Power BI Desktop, Power Query, DAX, Python (data prep), World Bank Indicators API (source 28, Global Findex).

## Source and licence

World Bank. 2025. *The Global Findex Database 2025.* Washington, DC: World Bank. Data via the World Bank Indicators API, source 28, last updated 6 October 2025. Licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Figures are survey estimates and are shown as published.

This project uses public data only. It contains no data from any bank or employer.

## What I learned

- Modelling survey indicators as a star schema, with demographic splits as attributes of the indicator dimension instead of extra columns.
- Writing DAX for irregular time series, where "previous period" means the previous survey wave.
- Turning a dashboard into product questions: the size of the phone-to-account gap, which segments to target first, and which barrier a product can actually remove.
