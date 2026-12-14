# Fort Wayne Crime Analysis (2023)

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)

I used Python to filter **154,478 police activity records** into **30,336 likely crime incidents**. I grouped the records by offense type, compared patterns by time and street corridor, and checked how reporting delays affected the hourly analysis.

**[View Python source](generate_fort_wayne_crime_report.py)** · [Open notebook](fort-wayne-crime-analysis-2023.ipynb) · [View charts and map on Kaggle](https://www.kaggle.com/code/shreyakb/crime-data-analysis-fort-wayne-2023) · [Read the report](https://app.notion.com/p/shreyakb/Fort-Wayne-Crime-Analysis-Report-2023-325ec7c005ac8031b78bf99048b4c015)

---

## Demo

![Bar chart of likely crime incidents by category. Property 46.7%, violent 23.5%, vehicle-related 11.4%, public order 10.4%, drug or alcohol 8.0%.](assets/incident-category-share.svg)

[Portfolio case study](https://www.shreyakb.com/work/fw-crime)

---

## Project Structure

| File | Purpose |
| --- | --- |
| [`generate_fort_wayne_crime_report.py`](generate_fort_wayne_crime_report.py) | Python pipeline that produces the filtered counts, tables, and charts in the report. |
| [`fort-wayne-crime-analysis-2023.ipynb`](fort-wayne-crime-analysis-2023.ipynb) | Kaggle exploration of the full activity log, including service calls, with code for charts and the interactive map. |
| [`year2023.ipynb`](year2023.ipynb) | Early data inspection and missing-value checks from the [upstream project](https://github.com/Galium-aparine/Crime-Research-2023-PFW). |
| [`assets/`](assets/) | Chart displayed in this README. |

---

## How It Works

1. **Scope the data.** Keep the 152,095 records reported in 2023 and tagged Fort Wayne.
2. **Classify likely crime records.** Match offense descriptions and incident labels to property, violent, vehicle-related, public-order, and drug or alcohol categories. Exclude routine service activity.
3. **Compare timing and location.** Normalize addresses to street corridors and summarize records by time, police area, and category.
4. **Check reporting lag.** Compare report time with the earliest recorded occurrence time. Flag the midnight spike as a potential timestamp artifact.

## Results

| Finding | Result |
| --- | --- |
| Largest category | Property incidents accounted for **46.7%** of retained records. |
| Highest daily average | July averaged **93.55** records per day. |
| Geographic concentration | The ten busiest police areas accounted for **28.1%** of retained records. |
| Reported within one hour | **62.4%** of property records and **93.6%** of violent records. |

Reporting coverage, broad occurrence windows, and the absence of population denominators limit comparisons of neighborhood risk.

---

## Run the Analysis

Download the [Kaggle input dataset](https://www.kaggle.com/datasets/shreyakb/fort-wayne-crimes-2023). Place `fortwayne2023.csv` and `offense_codes.xls` in a `data/` directory at the repository root. The [City of Fort Wayne Police Activity Log](https://www.cityoffortwayne.in.gov/698/Activity-Log) is the public source reference.

From the repository root with Python 3.10 or newer:

```bash
python -m pip install pandas matplotlib seaborn
python generate_fort_wayne_crime_report.py
```

The script writes charts and CSV tables to `fort_wayne_crime_report_output/`.

### Run the Exploratory Notebook

Place `disposition_codes.xls` and `incident_list.txt` alongside the two files in `data/`. Install the additional dependencies and open the notebook in Jupyter. The map cells require internet access for geocoding.

```bash
python -m pip install jupyter numpy folium geopy xlrd openpyxl
jupyter notebook fort-wayne-crime-analysis-2023.ipynb
```

## Tech Stack

| Task | Tools |
| --- | --- |
| Data cleaning and aggregation | Python, pandas |
| Statistical charts | Matplotlib, Seaborn |
| Interactive mapping | Folium, geopy |
| Exploratory analysis | Jupyter, Kaggle |

The Kaggle notebook credits Shreya Kb as owner and Kanan Badwal as editor.
