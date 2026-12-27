After inflation, an hour's work in the EU pays about what it did in 2019. This dataset follows hourly wages in 30 European countries, before and after inflation, quarter by quarter.

## What stands out

- **Italian wages buy 5% less than in 2019**, and less than in 2008.
- **Germany and France are down slightly**, by 1% to 2%, and Spain is level. Another Eurostat measure is kinder to Germany and Spain (see below).
- **Eastern Europe has pulled ahead.** After inflation wages are up by about half in Bulgaria and Serbia, by a third in Hungary and by a quarter in Poland.
- **Greek wages still buy a fifth less than in 2004**, though they have grown about 11% since 2019.
- **Pay did rise, but so did prices.** Before inflation, EU wages are 29% higher than in 2019.

These figures compare the four quarters to September 2026 with the average of 2019.

## Data

`data/quarterly.csv`: one row per country and quarter, with an index of hourly wages, an index of consumer prices, wages after inflation (2019 = 100) and their average over four quarters. Most countries start in 2000, Germany in 1996, France and the EU between 2008 and 2009.

## Caveats

- **An index compares a country with itself.** It doesn't say where pay is highest.
- **This is average pay per hour, before tax**, not the pay rise of a typical worker. It moves when the mix of jobs changes, and it jumped in 2020, partly because many low-paid people were not working.
- **Another measure gives a different answer for some countries.** Eurostat's national accounts, which include farming, put hourly wages after inflation about 6% above 2019 in Spain, 3% above in Greece and 2% above in Germany. For Italy they show a bigger fall, of 7%. For the EU, France, Poland and Hungary the two are close.
- **Some series have breaks**, marked in the last column. Romania's wages jump in early 2018 and Lithuania's in early 2019, by more than a fifth in one quarter, so don't compare across those dates. Serbia (2018), Hungary (2019) and Germany (2022) have breaks too.
- **It covers industry, construction and services**, public services included, but not farming.
- **We worked out the wages after inflation**, using Eurostat's consumer price index for each country. National figures may use another price index and differ.
- **Figures are often provisional** and get revised. Belgium stops in 2025; Malta has gaps before 2019.
- **The United Kingdom and Switzerland are not in Eurostat's table.** See [UK weekly earnings](https://datahub.io/core/uk-weekly-earnings).

## Source and licence

Eurostat, [Labour cost index](https://doi.org/10.2908/LC_LCI_R2_Q) and [Harmonised index of consumer prices](https://doi.org/10.2908/PRC_HICP_MINR), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We joined the two and worked out the real wages; Eurostat is not responsible for the result.

See also [average wages in rich countries](https://datahub.io/core/oecd-average-wages), [EU inflation](https://datahub.io/core/eu-inflation-monthly) and [house prices and rents by European country](https://datahub.io/core/europe-house-prices-and-rents).

## Upkeep

Updated quarterly: Eurostat publishes in the middle of March, June, September and December, about eleven weeks after the quarter ends, and a job fetches and checks the figures. Figures quoted here and in the chart text run to the third quarter of 2026.
