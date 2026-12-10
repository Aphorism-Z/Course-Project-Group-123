# GDP, Electricity Access, and Life Expectancy

## Contributors
- Owen Rives
- Alexander Zhao
- Xingyi Wang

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
