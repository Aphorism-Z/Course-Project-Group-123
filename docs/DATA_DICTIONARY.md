# Data Dictionary

Description of every column in the project's data files. Source: World Bank World Development Indicators, last updated 2026-10-08. License: CC BY 4.0 (see [DATA_LICENSE.md](../DATA_LICENSE.md)).

## 1. Raw Workbooks (`data/raw/`)

3 `.xlsx` files with identical layouts (header on row 5, 266 rows):
[GDP](../data/raw/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.xlsx),
[life expectancy](../data/raw/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.xlsx),
[electricity access](../data/raw/API_EG.ELC.ACCS.ZS_DS2_en_csv_v2_987.xlsx).

| Column | Description | Type | Missing values |
|---|---|---|---|
| Country Name | Name of the entity (country, territory, etc.) | text | none |
| Country Code | World Bank code for the entity | text | none |
| Indicator Name | Name of the indicator; same value on every row | text | none |
| Indicator Code | World Bank indicator code; same value on every row | text | none |
| 1960 ... 2025 | One column per year (66 columns); the value of the indicator in that year | number | blank cell = no value reported |

## 2. Cleaned, Long-format Files (`data/cleaned/`)
[gdp_long.csv](../data/cleaned/gdp_long.csv), [life_expectancy_long.csv](../data/cleaned/life_expectancy_long.csv),
[electricity_access_long.csv](../data/cleaned/electricity_access_long.csv). Each has 17,556 rows (266 entities, 66 years per entity) and the columns shown below:

| Column | Description | Type |
|---|---|---|
| Country Code | World Bank code for the entity | text |
| Country Name | Name of the entity (country, territory, etc.) | text |
| Year | Year of the observation | integer |
| GDP | Gross domestic product, current US dollars; blank if not reported | number |
| LifeExpectancy | Life expectancy at birth, in years; blank if not reported | number |
| ElectricityAccess | Percent of the population with electricity access; blank if not reported | number |

## 3. Integrated dataset ([world_bank_integrated.csv](../data/cleaned/world_bank_integrated.csv))

17,556 rows; Unique key = `Country Code` + `Year`.

| Column | Description | Type | Unit | Valid/Observed Range |
|---|---|---|---|---|
| Country Code | World Bank code for the entity | text | none | |
| Country Name | Name of the entity (country, territory, etc.) | text | none | |
| Year | Year of the observation | integer | year | 1960 to 2025 |
| GDP | Gross domestic product, current US dollars; blank if not reported | number | current US dollars | >0 |
| ElectricityAccess | Percent of the population with electricity access; blank if not reported | number | percent of population | 0 to 100 |
| LifeExpectancy | Life expectancy at birth, in years; blank if not reported | number | years | 10.989 to 86.497 |

## 4. Additional Notes
- Blank cells mean that the World Bank reports no value, it does not mean zero.
- Some rows are not countries. Despite the `Country Code` and `Country Name` labels, the files also include regions, income groups, and the world total, and no column flags which rows these are. 
- Electricity access starts in 1990. Life expectancy and electricity access end in 2024, while GDP has partial values for 2025.
- Life expectancy has no fixed bound, so the range shown is what appears in the data.
