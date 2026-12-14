# Fort Wayne Crime Analysis (2023)

I used **Python, pandas, and Matplotlib** to analyze **154,478 police activity records** and identify **30,336 records that met my criteria for likely crime incidents**. I examined how the mix of incidents varied by time and location, and checked how reporting delays and timestamp artifacts affected the interpretation.

[Open the full Kaggle notebook](https://www.kaggle.com/code/shreyakb/crime-data-analysis-fort-wayne-2023) · [Read the Notion report](https://app.notion.com/p/shreyakb/Fort-Wayne-Crime-Analysis-Report-2023-325ec7c005ac8031b78bf99048b4c015) · [View the portfolio case study](https://www.shreyakb.com/work/fw-crime)

## What I did

| Step | Method | Records |
| --- | --- | ---: |
| Inspect the source log | Review incident labels, area codes, and report and occurrence timestamps. | 154,478 |
| Filter to Fort Wayne | Keep records tagged with Fort Wayne in the city field. | 152,095 |
| Build the analysis dataset | Apply conservative incident-label rules to retain likely crime records and exclude routine service activity. | 30,336 |

I grouped retained records into five categories and compared their counts by month, day of week, hour, area code, and street corridor. I also compared the recorded occurrence times with reporting times to assess how much confidence to place in hourly patterns.

## What I found

![Bar chart of retained records by category. Property 46.7%, violent 23.5%, vehicle-related 11.4%, public order 10.4%, drug or alcohol 8.0%.](assets/incident-category-share.svg)

- **July had the highest daily average** at 93.55 records. Friday through Sunday accounted for 44.8% of the retained records.
- **Location rankings depended on what I measured.** The 10 highest-volume areas accounted for 28.1% of retained records. Some lower-volume corridors had roughly twice the citywide violent share within the analysis dataset.
- **Timestamp quality affected the hourly analysis.** Midnight entries showed a data-entry artifact. About 62.4% of property records were reported within an hour, compared with 93.6% of violent records.

The figures describe police records that met the analysis rules. They should be interpreted as recorded counts and category shares. Reporting coverage, broad occurrence windows, and the lack of population denominators limit comparisons of neighborhood risk.

## Data and notebooks

- [City of Fort Wayne Police Activity Log](https://www.cityoffortwayne.in.gov/698/Activity-Log) is the public reference for the activity log. The analysis used a 2023 CSV extract.
- [Kaggle notebook](https://www.kaggle.com/code/shreyakb/crime-data-analysis-fort-wayne-2023) contains the completed analysis. Open it there to view the code and outputs.
- [`year2023.ipynb`](year2023.ipynb) is the original exploratory notebook from the [upstream project](https://github.com/Galium-aparine/Crime-Research-2023-PFW). It shows early parsing and missing-value checks and references a local CSV path.
