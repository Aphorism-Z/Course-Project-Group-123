# GDP, Electricity Access, and Life Expectancy

## Contributors
- Owen Rives
- Alexander Zhao
- Xingyi Wang

## Data Profile

We use 3 indicators from the World Bank's World Development Indicators (WDI). Ther were downloaded as Excel workbooks on 2026-20-22, and the World Bank last updated them on 2026-10-08. The raw files are stored without any modification in [`data/raw/`](data/raw/), and their SHA-256 hashes are in [`CHECKSUMS.sha256`](data/raw/CHECKSUMS.sha256). Source URLS, indicator codes, and definitions are in [`docs/DATA_SOURCES.md`](docs/DATA_SOURCES.md).

| Dataset | Indicator code | Unit | Time period covered | Raw file |
|---|---|---|---|---|
| GDP (current US$) | `NY.GDP.MKTP.CD` | current US dollars | 1960–2025 (2025 partial) | [xlsx](data/raw/API_NY.GDP.MKTP.CD_DS2_en_csv_v2_512.xlsx) |
| Access to electricity (% of population) | `EG.ELC.ACCS.ZS` | percent of population | 1990–2024 | [xlsx](data/raw/API_EG.ELC.ACCS.ZS_DS2_en_csv_v2_987.xlsx) |
| Life expectancy at birth, total (years) | `SP.DYN.LE00.IN` | years | 1960–2024 | [xlsx](data/raw/API_SP.DYN.LE00.IN_DS2_en_csv_v2_1528.xlsx) |

**Structure:** The 3 raw workbooks share a layout, consisting of a single sheet with 4 title rows, one header row on row 5, and 266 rows of data. Each row is an entity which is identified by `Country Name` and `Country Code`. 4 Identifier columns are followed by one column for each year from 1960 to 2025 (66 columns), so the data is in wide format and requires reshaping before we can join them. A blank cell means that the World Bank did not report a value, not that the value is zero. The 266 entities include countries, regions, territories, and the world total, and the files don't include a column that indicates which is which.

**Storage and organization:** The data is tabular. The raw data is in `.xlsx`, and the cleaned long-format tables as well as the integrated dataset are stored as `.csv` in [`data/cleaned/`](data/cleaned/). Also, raw files are never edited. Scripts are in [`scripts/`](scripts/), generated results are in [`results/`](results/), and documentation is in [`docs/`](docs/). The data dictionary ([`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md)) describes every column in all 3 file groups.

**Legal and ethical constraints:** All 3 datasets are licensed under Creative Commons Attribution 4.0 (CC BY 4.0). We credit the World Bank, link the license, and mark our cleaned and integrated files as modified versions of the original raw files (as shown in [`DATA_LICENSE.md`](DATA_LICENSE.md). Our code is released under the MIT license ([`LICENSE`](LICENSE)). The data is aggregate national statistics and contains no personal information. The main ethical risk is misinterpretation, and therefore the following disclaimers are added: Total GDP in current US $ measures the size of the economy of a given entity, not income person, so comparisons across countries of different sizes should take this into consideration.

**How the datasets relate to our questions:** Our main question is how GDP, life expectancy, and access to electricity are related across countries and regions. Each dataset supplies one of the 3 measures of interest: economic output, health quality, and infrastructure. They share the identifiers `Country Code` and `Year`, which is helpful because it let us join them into one table with one row per entity per year.

**Metadata:** A Schema.org description of the integrated dataset is in [`metadata.jsonld`](metadata.jsonld). It records the sources, license, creators, coverage, and variables.

## Data Cleaning

We used [clean_data.py](scripts/clean_data.py) to reshape three World Bank Excel files from wide to long format. In the original files, each year had its own column. After reshaping, each row represented one World Bank reporting entity in one year. This gave all three datasets the same structure for merging.

We used [integrate_data.py](scripts/integrate_data.py) to join the tables on `Country Code` and `Year`. We used country codes as identifiers and an outer join to retain all entity-year pairs. Missing indicator values stayed blank so that missing observations would not be treated as zero. The [integrated dataset](data/cleaned/world_bank_integrated.csv) contains 17,556 rows, of which 7,817 have values for all three indicators.

## Findings

### Analysis sample

We chose 2024 because it was the most recent year with data for all three indicators. The [analysis script](analyze_data.py) matches country codes to World Bank classifications and excludes aggregates such as world totals, regions, and income groups. After keeping only rows with all three indicators, we had 199 individual economies for the analysis. All three correlations use this same sample.

### Preliminary results

| Indicator pair | Spearman correlation |
| --- | ---: |
| Total GDP and life expectancy | 0.448 |
| Total GDP and electricity access | 0.285 |
| Electricity access and life expectancy | 0.783 |

All three relationships were positive. Electricity access and life expectancy had the strongest association. The scatter plot shows that economies with higher total GDP tended to have longer life expectancy, with substantial variation among economies with similar GDP.

![Scatter plot of total GDP and life expectancy across 199 economies in 2024](results/gdp_vs_life_expectancy.png)
![Total GDP and electricity access in 2024](results/gdp_vs_electricity_access.png)

![Electricity access and life expectancy in 2024](results/electricity_access_vs_life_expectancy.png)
