# Fabric app: live data facts (2026-12-19)

Source: scripts/09_app/01_app_data_checks_readonly.py, raw rows in docs/notes/fabric-app-data-checks.json. All [live].

- Sales by year: 2011 7.08M (2,216 orders), 2012 5.84M (3,269 orders), 2013 16.34M (21,287 orders). 2010 and 2014 are partial (2014 = 45.6K, 871 orders). 15 orders have no date.
- 2012 sales fell 17% while orders rose 48%: sales per order dropped. Good finding for the findings panel.
- Accessories and Clothing were near zero in 2012 (under 600 per country) and real in 2013. Add-ons started in 2013.
- Bikes 2013 vs 2012 by country: United States 1.43M to 4.89M, Australia 2.13M to 4.14M, others roughly 2.3 to 3 times.
- 2013 top product gainers: Mountain-200 sizes (+0.54M to +0.60M each). Top decliners: Road-250 Red sizes (down to -0.39M).
- Country n/a holds 0.2M of 2013 bikes. Show it as its own group.
- Target screen: base year 2013 (last full year). Targets for 2014 per country and category: 7 countries x 3 categories = 21 cells.
- Query gap: the month-level check returned one blank row; fix the filter before the build.
- The FabricIQ query tool returned no rows today; the REST script works.
