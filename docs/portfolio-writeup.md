# Portfolio write-up: Bangladesh Financial Inclusion Dashboard

**One line:** A Power BI report on why fewer than half of Bangladeshi adults have an account when more than four in five own a phone.

**Tools:** Power BI, Power Query, DAX, Python, World Bank Global Findex data (CC BY 4.0)

**The problem.** Bangladesh is known for mobile money, but the World Bank's 2024 survey shows account ownership falling from 52.8% to 43.3% of adults while the rest of South Asia moved up. I wanted to see where the drop sits and what it means for anyone building financial products for the unbanked.

**What I built.** A five-page report over a star schema (one fact table, three dimensions, 953 data points from five survey waves). 32 DAX measures handle inclusion gaps in percentage points, change between irregular survey waves, the gap to the South Asia average and a country rank. A final page turns the charts into product questions.

**What it shows.**
- 82.4% of adults own a phone but only 43.3% have an account: a 39-point gap that a mobile-first product could reach.
- Mobile money accounts fell from 29.0% to 20.8%, and India has overtaken Bangladesh.
- Women trail men by 20 points on accounts and 21 points on digital payments.
- 70% of adults borrowed in the past year, but under 2% got a loan by phone.

**What I'd do next.** Add Bangladesh Bank's monthly mobile money statistics to see whether transaction volumes tell the same story as account ownership, and segment the barrier questions by gender.

[View the repo](https://github.com/razwanabdullah/bangladesh-financial-inclusion-powerbi) · Data: World Bank Global Findex Database 2025, CC BY 4.0. Public data only; no employer data.
