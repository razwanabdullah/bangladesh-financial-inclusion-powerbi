# Build guide: Power BI Desktop (Windows)

About 2 to 3 hours the first time. You need Power BI Desktop (free) and the files in this folder.

## 1. Install and set up (10 min)

1. Install **Power BI Desktop** from the Microsoft Store (search "Power BI Desktop"). It's free and updates itself.
2. Open it, close the start screen, and save an empty report as `findex-bangladesh.pbix` inside this project folder.
3. **View > Themes > Browse for themes** and pick `theme/findex-theme.json`.

## 2. Load the data (15 min)

1. **Home > Get data > Text/CSV.** Load each file in `data/model/`: `FactFindex.csv`, `DimCountry.csv`, `DimIndicator.csv`, `DimYear.csv`.
2. For each one, press **Transform Data** instead of Load, and check the column types in Power Query:
   - `FactFindex`: CountryCode = Text, Year = Whole number, IndicatorID = Text, Value = Decimal number.
   - `DimYear`: Year and FindexEdition = Whole number.
   - `DimIndicator`: LabelSort, SegmentSort, IndicatorSort = Whole number.
   - `DimCountry`: CountrySort = Whole number.
3. If Value shows errors, your Windows region uses a comma for decimals. Fix it with **right-click the column > Change Type > Using Locale > Decimal number, English (United States)**.
4. **Close & Apply.**

## 3. Build the star schema (10 min)

In **Model view**, make three relationships (drag the key from the fact table onto the dimension). All are many-to-one, single direction:

| From (many) | To (one) |
|---|---|
| `FactFindex[CountryCode]` | `DimCountry[CountryCode]` |
| `FactFindex[Year]` | `DimYear[Year]` |
| `FactFindex[IndicatorID]` | `DimIndicator[IndicatorID]` |

Power BI may create some of these on its own. Check each one, and delete any relationship between two dimension tables.

Then set the sort orders (select the column in Table view > **Column tools > Sort by column**):
- `DimCountry[CountryName]` by `CountrySort`
- `DimIndicator[ShortLabel]` by `LabelSort`
- `DimIndicator[Segment]` by `SegmentSort`

Hide the key and sort columns from report view (right-click > Hide in report view), so the field list stays clean.

## 4. Add the measures (20 min)

1. **Home > Enter data**, name the table `_Measures`, load it with its one empty column.
2. Open `dax/measures.dax`. For each measure: select `_Measures`, **New measure**, paste one measure (name, `=` and the formula), press Enter.
3. Format them in **Measure tools**:
   - Every measure ending in `%`: Percentage, 1 decimal.
   - Every measure ending in `(pts)`: Custom format `+0.0" pts";-0.0" pts";0.0" pts"`.
4. Delete the empty column in `_Measures`. The table moves to the top of the field list with a calculator icon.

**Check your numbers before you build visuals.** Make a table with CountryName, Year and `Account %`. Bangladesh should show 52.8% in 2021 and 43.3% in 2024, and India 89.0% in 2024. `Account Change (pts)` for Bangladesh in 2024 should be -9.5 pts.

## 5. Build the pages (1 to 2 hours)

Follow `docs/report-layout.md` page by page. Tips:
- Put the Year and Country slicers on page 1, then copy and paste them onto the other pages and choose **Sync** so they stay in step.
- For the Bangladesh-blue bars: select the bar chart > **Format > Bars > Colors > fx > Format style: Field value > `Bar Colour`**.
- Give every visual a title that states the finding, not the field. "Account ownership fell to 43% in 2024" works better than "Account % by Year".

## 6. Publish (15 min)

1. Save the `.pbix`.
2. **File > Export > Export to PDF** for a static copy, and take a screenshot of each page (Win + Shift + S). Save them as `screenshots/page1-overview.png` and so on, for the README.
3. Optional: **Publish** to the Power BI Service. This needs a work or school account, so don't use your Prime Bank account for a personal project. A Waikato student account may work from July 2027. Until then, the PDF, screenshots and the `.pbix` on GitHub are enough.
4. Record a 30 to 45 second screen clip clicking through the slicers (Win + Alt + R with Xbox Game Bar, or Clipchamp). That clip is for LinkedIn and Facebook.

## 7. Push to GitHub

Create a repo, for example `bangladesh-financial-inclusion-powerbi`, and add this folder: `README.md`, `data/`, `dax/`, `docs/`, `theme/`, `scripts/`, `screenshots/` and the `.pbix`. The `.pbix` holds only public data, so it's safe to commit.
