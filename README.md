# GDP, Electricity Access, and Life Expectancy

## Contributors
- Owen Rives
- Alexander Zhao
- Xingyi Wang

## Summary

This project examines how total gross domestic product (GDP), access to electricity, and life expectancy are related across economies. An economy’s total output provides one way to describe its size, while electricity access and life expectancy capture different aspects of living conditions. Studying these indicators together lets us ask whether economies with higher total output also tend to have broader electricity access and longer life expectancy, and which of the three pairs of indicators has the strongest association.

We used three indicators from the World Bank’s World Development Indicators: GDP in current US dollars, electricity access as a percentage of the population, and life expectancy at birth in years. The original workbooks list reporting entities in rows and years in columns. We reshaped each workbook so that every row represented one reporting entity in one year, then joined the three tables on country code and year. The outer join retained all 17,556 entity-year pairs, including years and entities with missing measurements. Of those rows, 7,817 had values for all three indicators. This integrated table preserves the broader historical coverage and allows readers to see where the source series have gaps. [Data sources](docs/DATA_SOURCES.md) · [Integrated dataset](data/cleaned/world_bank_integrated.csv)

For the main analysis, we focused on 2024, the latest year in the downloaded workbooks with observations for all three indicators. We used World Bank classifications to exclude aggregates such as regions, income groups, and the world total. After restricting the analysis to rows with all three measurements, we had 199 individual economies. We calculated Spearman rank correlations for each indicator pair using the same sample. This method measures whether economies that rank higher on one indicator also tend to rank higher on the other, without assuming a linear relationship between the measurements. [Analysis script](analyze_data.py)

All three relationships were positive in the 2024 sample. Electricity access and life expectancy had the strongest association, with a Spearman correlation of 0.783. Total GDP and life expectancy had a correlation of 0.448, and total GDP and electricity access had the weakest association, at 0.285. The GDP and life expectancy scatter plot also shows substantial variation in life expectancy among economies with similar total output. Taken together, the results show that electricity access was more closely associated with life expectancy than total GDP was in this sample. [GDP and life expectancy scatter plot](results/gdp_vs_life_expectancy.png) · [Detailed findings](#findings)

The interpretation depends on what each indicator measures and which economies enter the analysis. Total GDP in current US dollars measures the size of an economy and is influenced by population size and exchange rates. Electricity access measures the share of the population with access and leaves questions about reliability and affordability open. The correlations describe a single year and do not establish whether one indicator causes changes in another. Other factors, such as income per person and public infrastructure may also help explain the patterns. The findings apply to the 199 economies with complete data in 2024. The broader dataset makes it possible to investigate whether these relationships also appear in earlier years, although the set of economies with complete observations can change from year to year.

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

## Data Quality

We assessed the quality of three World Bank World Development Indicators before and after integration: GDP in current US dollars, access to electricity as a percentage of the population, and life expectancy at birth in years. Before integration, we examined the values, coverage, and identifiers in each workbook to determine whether the datasets could be joined. After integration, we checked whether the resulting table preserved the cleaned input values and their reporting gaps. [Raw quality report](results/quality_report_raw.md) · [Integrated quality report](results/quality_report_integrated.md)

### Accuracy

The raw assessment examined each indicator’s minimum and maximum and flagged year-to-year changes above 50% for review. It flagged 194 changes in GDP, 58 in electricity access, and 16 in life expectancy. We also compared selected observations with a second published source. Italy’s 1975 life expectancy was 72.6473 years in our data and 72.65 years in the comparison source. Japan’s 2001 GDP was approximately $4.4 trillion in our data and $4.534 trillion in the comparison source. These spot checks provide limited evidence about the accuracy of the source data, and the GDP discrepancy remains unresolved. [Raw quality report](results/quality_report_raw.md) · [Manual spot-check notes](docs/raw_data_quality_notes.md)

After integration, we found zero negative GDP values, zero electricity access values outside 0–100%, and zero life expectancy values outside 0–120 years. We also compared each integrated indicator against its cleaned input using country code and year. The comparison found zero value differences, and missing values stayed missing. Together, these checks show that the join preserved the cleaned observations and that the reported values passed basic plausibility checks. [Integrated quality report](results/quality_report_integrated.md) · [Status report](StatusReport.md)

### Completeness

Each raw workbook had 266 reporting entities and 66 year columns. Across that full grid, 15.6% of GDP values, 53.7% of electricity access values, and 2.1% of life expectancy values were missing. The electricity access figure includes the years before the series begins in 1990, so it reflects both the shorter reporting period and gaps within that period. [Raw quality report](results/quality_report_raw.md)

The outer join retained all 17,556 expected entity-year pairs and introduced no unexpected pairs. The missing percentages stayed the same after integration. Of the integrated rows, 7,817 (44.5%) contained all three indicators, and 127 contained none. A total of 260 entities had at least one year with all three values. For the 2024 analysis, we excluded aggregates and used the same 199 individual economies with complete observations for all three correlations. The findings therefore describe the economies included in that sample. [Integrated quality report](results/quality_report_integrated.md) · [Findings](#findings)

### Timeliness

The World Bank workbooks record a last-updated date of October 8, 2026, and we downloaded them on October 22, 2026. The latest observation year differs by indicator. GDP has observations from 1960 through 2025, life expectancy from 1960 through 2024, and electricity access from 1990 through 2024. After integration, the 2025 rows contained 234 GDP observations and no observations for the other two indicators. We chose 2024 for the analysis because it was the latest year in the downloaded files with observations for all three indicators. It had 247 complete rows before excluding aggregates. [Source documentation](docs/DATA_SOURCES.md) · [Status report](StatusReport.md)

### Consistency

The three workbooks contained the same 266 country codes, with no duplicates within any workbook and no conflicting names across workbooks. They also used the same year labels. Once we reshaped the year columns into rows, country code and year identified a single row in each input. The shared identifiers and the 1990–2024 overlap made it feasible to join the datasets and compare the three indicators for the same reporting entity and year. [Raw quality report](results/quality_report_raw.md) · [Manual spot-check notes](docs/raw_data_quality_notes.md)

The integrated table had zero exact duplicates, zero duplicate country-year keys, zero missing codes or years, and zero codes associated with multiple names. All codes followed the three-uppercase-letter format, and the year column contained integers. Combined with the value comparisons and the complete set of expected keys, these results show that the integration preserved the source coverage and produced one row per reporting entity and year. [Integrated quality report](results/quality_report_integrated.md)

## Data Cleaning

We used [clean_data.py](scripts/clean_data.py) to reshape three World Bank Excel files from wide to long format. In the original files, each year had its own column. After reshaping, each row represented one World Bank reporting entity in one year. This gave all three datasets the same structure for merging.

We used [integrate_data.py](scripts/integrate_data.py) to join the tables on `Country Code` and `Year`. We used country codes as identifiers and an outer join to retain all entity-year pairs. This preserved records from years when some indicators had data and others were missing. For example, GDP and life expectancy have observations before 1990, when electricity access data are unavailable. Missing indicator values stayed blank so that missing observations would not be treated as zero. The [integrated dataset](data/cleaned/world_bank_integrated.csv) contains 17,556 rows, of which 7,817 have values for all three indicators.

During integration, we checked that each combination of Country Code and Year appeared at most once in each cleaned table. This prevented duplicate keys from multiplying rows during the merge and inflating the number of observations.

## Findings

### Analysis sample

We compared total GDP, electricity access, and life expectancy across 199 individual economies in 2024. We chose 2024 because it was the latest year in the archived World Bank workbooks with observations for all three indicators. The integrated dataset had 247 reporting entities with complete data that year, including regional and income-group aggregates. We used World Bank classifications to exclude aggregates and kept only individual economies with all three measurements. Using the same 199 economies for each comparison lets us compare the strength of the three associations without changing the sample. [Analysis script](analyze_data.py) · [Integrated data quality report](results/quality_report_integrated.md)

### Relationships among the indicators

We calculated Spearman rank correlations, which measure whether economies that rank higher on one indicator also tend to rank higher on another. All three correlations were positive, and their magnitudes differed substantially.

| Indicator pair | Spearman correlation |
| --- | ---: |
| Total GDP and life expectancy | 0.448 |
| Total GDP and electricity access | 0.285 |
| Electricity access and life expectancy | 0.783 |

**Electricity access and life expectancy** had the strongest association, at **0.783**. Economies where a larger share of the population had access to electricity generally ranked higher in life expectancy. Among the two indicators we compared with life expectancy, electricity access tracked its ranking more closely than total GDP did. 

![Scatter plot of electricity access and life expectancy in 2024](results/electricity_access_vs_life_expectancy.png)

**Figure 1.** Access to electricity as a share of the population and life expectancy at birth.

**Total GDP and life expectancy** had a positive association of **0.448**. The scatter plot shows that economies with higher total GDP tended to have longer life expectancy, with substantial variation among economies of similar economic size. Each point represents one economy, and the logarithmic GDP axis makes it possible to show economies of very different sizes on the same chart.

![Scatter plot of total GDP on a logarithmic scale and life expectancy across 199 economies in 2024](results/gdp_vs_life_expectancy.png)

**Figure 2.** Total GDP in current US dollars and life expectancy at birth across 199 economies in 2024.

**Total GDP and electricity access** had the weakest association, at **0.285**. Economies with larger total output tended to rank somewhat higher in electricity access, though the relationship was weaker than for either pair involving life expectancy. Total GDP describes the size of the whole economy, while electricity access describes the share of residents with access. A high ranking in economic size therefore gives limited information about where an economy ranks in electricity coverage. 

![Scatter plot of total GDP on a logarithmic scale and electricity access across 199 economies in 2024](results/gdp_vs_electricity_access.png)

**Figure 3.** Total GDP in current US dollars and access to electricity as a share of the population.

### Interpretation and limitations

These results describe a cross-section of economies in one year. The correlations cannot establish whether expanding electricity access increases life expectancy. Income per person, health services, and other infrastructure could help explain why the two indicators move together. Total GDP also reflects population size, which matters when comparing it with a percentage or a measure of longevity. Finally, the analysis covers economies with complete observations in 2024. Different reporting coverage in earlier years could change both the sample and the strength of the associations. [Data sources and indicator definitions](docs/DATA_SOURCES.md)

## Future Work

### Lessons learned

- **Assessing quality before cleaning shaped our later decisions:** The raw quality report showed that the three indicators cover different years. Specifically, electricity access starts in 1990, and life expectancy and electricity access end in 2024. We also found that the files mix countries with regional and income-group entities, and many year-to-year changes are large. Those findings determined which year we analyzed and which rows we excluded, and we found this to be successful. Going forward, we would repeat this work on any new dataset.

- **A recorded check only helps if it actually runs:** We stored SHA-256 hashes for the raw files, but a review showed that the checksum list used different filenames than the files on disk, so a verification would have failed even though the hashes themselves were correct. If we tested each artifact with a new copy of the repository, we could stop this error early.

- **Naming conventions need to be established as soon as possible:** Scripts written separately used different labels for the same thing (for example `Year` and `year`, or `life_exp` and `LifeExpectancy`), which caused errors when code was combined. Better communication and planning out our project at the start would have likely avoided them.

- **Reproducibility depends on every input being stored:** Our country classification step relies on a live World Bank service, so its results can change and cannot be run offline, and so we learned that inputs like this should be saved in the repository with a checksum.

### Potential future work

- **Move beyond a single year for analysis:** Our analysis uses the year 2024 for 199 economies. Because all three indicators overlap from 1990 to 2024, we could expand this to show if the relationships hold in other years and how they change over time, for instance whether electricity access in one year predicts later life expectancy.

- **Test how sensitive the results are to missing data:** We kept only economies with all three indicators. If we repeated the analysis with other sample rules, such as different years, we could show whether our conclusions depend on who is left out.

- **Investigate any flagged values from the assessments:** The raw assessment flagged year-to-year changes above 50% (GDP had 194, electricity access had 58, and 16 in life expectancy), and we didn't remove any. Reviewing the largest of them using outside sources and resolving the Japan 2001 GDP discrepancy from our spot-checks, we could likely make the accuracy assessment a bit stronger.

- **Add more indicators related to our question:** We could look for metrics such as health spending, education, or income inequality to help separate the effects of wealth, infrastructure, and health. This would also bring in a fourth source and make the integration more demanding.

- **Treat the results as if they did not affect one another:** Our correlations from our analysis show that these indicators move together and disproves that any one of the indicators causes another. If we had a stronger design, we could potentially control for outliers or external effects, such as regional differences or conflict.

## Challenges

To start, there was uneven coverage across our indicators as they did not cover the same years. Electricity access starts in 1990, life expectancy and electricity access end in 2024, and GDP reaches 2025 with only 234 reported values. Taken together, only 44.5% of integrated rows have all three indicators. We kept every missing value during cleaning and integration, since dropping rows early would have hidden the gaps, and we chose 2024 for the analysis because it is the latest year with all three measures.

Along with this, there were no indicators showing the difference between entities that were countries and entities that were not countries. The datasets include regions, income groups, and the world total as well as individual countries, and there is no column that marks which is which. Comparing them directly would have mixed economies with groups of economies. We retained all records in the integrated table and used World Bank country classifications in the analysis to exclude aggregates, which left 199 individual economies in the 2024 sample.

Telling errors from real events was another challenge. Our checks found 194 year-to-year changes above 50% in GDP, 58 in electricity access, and 16 in life expectancy. Some are real, such as the lowest life expectancy value (10.989 for South Sudan in 1988), as it was supported by an outside source and kept. Others are harder to judge, and our spot-check of Japan's 2001 GDP differed by about 3% from a second source without a clear explanation. We did not remove any flagged values and recorded the open questions in our notes instead.

Along with this, the source files had a somewhat strange/awkward format. The workbooks have title rows above the header, one column per year, and year headers that pandas can read as numbers. Reshaping them to one row per entity and year and keeping the column names consistent between scripts written by different people was a bit of a struggle and took a few rounds of fixes.

We also had some struggles keeping documentation and code accurate with one another. For one, the checksum list used file names with underscores while the files on disk used dots, and a quality report printed a placeholder for the release date because of an indexing mistake. We found these by carefully reading the repository, specifically the results, and consulting the rubric/instructions, and we were eventually able to correct them.

Finally, despite our efforts, our team found some difficulty working together in GitHub. We worked together on scripts, reports, and documentation, so we had to coordinate things like file names, folder layout, and which scripts depended on another person’s outputs. Early into the project, some folders were created in the wrong place and we had to move them. We made the effort to pull often and commit in small pieces at a time which helped, and our timeline also slipped by about a week for cleaning and integration, which we recorded in the status report.


## Reproducing

Clone or download this repository and open its root folder in a terminal. Then run `python run_all.py`. [run_all.py](run_all.py)

The runner verifies the three archived World Bank workbooks against the SHA-256 manifest and downloads a copy from the pinned archive if a workbook is missing or fails verification. It then assesses raw data quality, reshapes the workbooks, joins the indicators on country code and year, checks the integrated data, and runs the analysis. Each stage runs as a separate script, and the runner stops if a stage fails. [Data sources](docs/DATA_SOURCES.md)

The integrated dataset should contain **17,556 rows**, including **7,817** with values for all three indicators. The reported 2024 analysis used **199 individual economies**. The analysis prints the Spearman correlations and saves three scatter plots in `results/`. It requires internet access to retrieve live World Bank country classifications, which can change over time and affect the sample. [Integrated dataset](data/cleaned/world_bank_integrated.csv) · [Findings](#findings) · [Results](results/)

## References

### Data sources

- World Bank. (2026). *GDP (current US$)* (NY.GDP.MKTP.CD) [Data set]. World Development Indicators. Workbook downloaded October 22, 2026. [Indicator page](https://data.worldbank.org/indicator/NY.GDP.MKTP.CD)
- World Bank. (2026). *Access to electricity (% of population)* (EG.ELC.ACCS.ZS) [Data set]. World Development Indicators. Workbook downloaded October 22, 2026. [Indicator page](https://data.worldbank.org/indicator/EG.ELC.ACCS.ZS)
- World Bank. (2026). *Life expectancy at birth, total (years)* (SP.DYN.LE00.IN) [Data set]. World Development Indicators. Workbook downloaded October 22, 2026. [Indicator page](https://data.worldbank.org/indicator/SP.DYN.LE00.IN)

The exact workbook copies and their SHA-256 checksums are archived in the repository. [Raw files](data/raw/) · [Checksum manifest](data/raw/CHECKSUMS.sha256) · [Source documentation](docs/DATA_SOURCES.md)
