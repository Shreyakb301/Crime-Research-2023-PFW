# Fort Wayne Crime Analysis (2023)

I used **Python, pandas, and Matplotlib** to turn 154,478 police activity records into a dataset of **30,336 likely crime incidents**. I analyzed when and where those records were concentrated and checked whether reporting delays distorted the hourly patterns.

[GitHub notebook](fort-wayne-crime-analysis-2023.ipynb) · [Kaggle notebook](https://www.kaggle.com/code/shreyakb/crime-data-analysis-fort-wayne-2023) · [Notion report](https://app.notion.com/p/shreyakb/Fort-Wayne-Crime-Analysis-Report-2023-325ec7c005ac8031b78bf99048b4c015) · [Portfolio case study](https://www.shreyakb.com/work/fw-crime)

![Bar chart of retained records by category. Property 46.7%, violent 23.5%, vehicle-related 11.4%, public order 10.4%, drug or alcohol 8.0%.](assets/incident-category-share.svg)

## What I did

| Step | Method | Records |
| --- | --- | ---: |
| Inspect the activity log | Profile missing values, incident labels, area codes, and timestamps. | 154,478 |
| Filter to Fort Wayne | Keep records tagged Fort Wayne in the city field. | 152,095 |
| Build the crime-focused dataset | Match offense descriptions and incident labels to five crime categories. Exclude routine activity such as traffic stops, alarms, and welfare checks. | 30,336 |

I normalized street addresses into corridors, compared counts and category shares by corridor and police area, and measured the delay between recorded occurrence and reporting times.

## What I found

- **Property incidents made up 46.7%** of the filtered records. July had the highest daily average at **93.55 records**, and Friday through Sunday accounted for **44.8%**.
- **The ten highest-volume police areas accounted for 28.1%** of the filtered records. Some lower-volume corridors had about twice the citywide share of violent incidents within the dataset.
- **Reporting delays varied by category.** About **62.4%** of property records and **93.6%** of violent records were reported within one hour. The midnight spike partly reflected date-only occurrence records.

These are counts and shares of recorded incidents. Reporting coverage, broad occurrence windows, and the absence of population denominators limit comparisons of neighborhood risk.

## Explore the code

- [`fort-wayne-crime-analysis-2023.ipynb`](fort-wayne-crime-analysis-2023.ipynb) contains the Kaggle exploration of the full activity log, with static charts and the code for the interactive map. Kaggle credits Shreya Kb as owner and Kanan Badwal as editor.
- The [follow-up report](https://app.notion.com/p/shreyakb/Fort-Wayne-Crime-Analysis-Report-2023-325ec7c005ac8031b78bf99048b4c015) applies the stricter filter behind the findings above. The notebook uses broader activity labels and includes service calls.
- [`year2023.ipynb`](year2023.ipynb) contains early parsing and missing-value checks from the [upstream project](https://github.com/Galium-aparine/Crime-Research-2023-PFW).

### Run the exploratory notebook locally

1. Download the [Kaggle input dataset](https://www.kaggle.com/datasets/shreyakb/fort-wayne-crimes-2023) and put `fortwayne2023.csv`, `offense_codes.xls`, `disposition_codes.xls`, and `incident_list.txt` in a `data/` folder next to the notebook. The [City of Fort Wayne Police Activity Log](https://www.cityoffortwayne.in.gov/698/Activity-Log) is the public reference for the source data.
2. Run `python -m pip install jupyter pandas numpy matplotlib seaborn folium geopy xlrd openpyxl`.
3. Open the notebook in Jupyter from the repository folder. The map section uses the online Nominatim geocoder and can be skipped when running offline.
