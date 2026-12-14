from __future__ import annotations

import calendar
import re
from pathlib import Path

import matplotlib
import pandas as pd
import seaborn as sns

matplotlib.use("Agg")
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "fort_wayne_crime_report_output"
CHARTS_DIR = OUTPUT_DIR / "charts"
TABLES_DIR = OUTPUT_DIR / "tables"

DATA_DIR = BASE_DIR / "data"
RAW_DATA = DATA_DIR / "fortwayne2023.csv"
OFFENSE_CODES = DATA_DIR / "offense_codes.xls"

CATEGORY_ORDER = [
    "property",
    "violent",
    "vehicle_related",
    "public_order",
    "drug_alcohol",
]
DAY_ORDER = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
]
MONTH_ORDER = list(range(1, 13))
SEASON_ORDER = ["Winter", "Spring", "Summer", "Fall"]
CATEGORY_LABELS = {
    "property": "Property",
    "violent": "Violent",
    "vehicle_related": "Vehicle-related",
    "public_order": "Public-order",
    "drug_alcohol": "Drug/alcohol",
}
CATEGORY_COLORS = {
    "property": "#355070",
    "violent": "#b56576",
    "vehicle_related": "#6d597a",
    "public_order": "#e56b6f",
    "drug_alcohol": "#eaac8b",
}
SEASON_MAP = {
    12: "Winter",
    1: "Winter",
    2: "Winter",
    3: "Spring",
    4: "Spring",
    5: "Spring",
    6: "Summer",
    7: "Summer",
    8: "Summer",
    9: "Fall",
    10: "Fall",
    11: "Fall",
}
LATE_NIGHT_HOURS = {20, 21, 22, 23, 0, 1, 2}
EXCLUDE_TERMS = [
    "SUICIDE",
    "AUTO ACCIDENT",
    "TRAFFIC STOP",
    "ALARM",
    "ASSIST",
    "AMBULANCE",
    "MENTAL",
    "MISSING",
    "FOLLOWUP",
    "WARRANT",
    "C.O.P.S",
    "READ MOTOR NUMBER",
    "PICK UP",
    "SUBJECT DOWN",
    "JUVENILE INVESTIGATION",
    "JUVENILE PROBLEM",
    "ATTEMPT TO CONTACT",
    "ATTEMPT TO LOCATE",
    "MEET",
    "CITIZEN ASSIST",
    "CITIZEN DISPUTE",
    "DISTURBANCE",
    "SUSPICIOUS",
    "SUSPICION",
    "FAMILY FIGHT (NON VIOLENT)",
    "UNWANTED",
    "NUISANCE",
    "PARKING",
    "DISABLED VEHICLE",
    "WORK TRAFFIC",
    "TRAFFIC HAZARD",
    "MISSING PERSON",
    "JUVENILE RUNAWAY",
    "RUNAWAY",
    "ANIMAL",
    "ESCORT",
    "OPEN DOOR",
    "FOUND ITEMS",
    "LOST",
    "RECOVERY",
    "RECOVERED STOLEN VEHICLE",
    "DEATH",
    "FIRE",
    "NOT CLASSIFIED",
    "PROBLEM UNK",
    "AGENCY ASSIST",
    "RESCUE",
    "DEATH NOTIFICATION",
    "CAGE TRANSPORT",
    "PARTY LOCKED OUT",
    "UNSECURE PREMISES",
    "VEHICLE TOW",
    "SPECIAL ASSIGNMENT",
    "SERVING PROTECTIVE ORDER",
    "SEARCH WARRANT",
    "PROBATION",
    "CONFINED SPACE",
    "VEHICLE SERIAL # INSPECTION",
    "RE-READ MOTOR NUMBER",
    "IMPOUNDED VEHICLE",
    "TOWN TIME",
    "SERVING EVICTION",
    "LOST ITEM",
    "LOST/STOLEN PLATE",
    "READ IN PERSON",
]
OFFENSE_RULES = [
    (
        "violent",
        [
            "HOMICIDE",
            "ASSAULT",
            "BATTERY",
            "RAPE",
            "MOLEST",
            "ROBBERY",
            "SHOTS FIRED",
            "SHOOTING",
            "THREAT",
            "KIDNAPPING",
            "CRIMINAL CONFINEMENT",
            "STRANGULATION",
            "SEXUAL BATTERY",
            "CHILD SEX CRIME",
            "CUTTING/STABBING",
            "ASSAULT WITH",
            "BOMB THREAT",
            "WEAPONS OFFENSE",
            "FIREARM",
            "STALKING",
        ],
    ),
    (
        "property",
        [
            "THEFT",
            "SHOPLIFT",
            "BURGLARY",
            "CRIMINAL MISCHIEF",
            "VANDALISM",
            "TRESPASS",
            "FRAUD",
            "EMBEZZLEMENT",
            "COUNTERFEITING",
            "FORGERY",
            "ARSON",
            "STOLEN PROPERTY",
            "UNAUTHORIZED ENTRY OF VEHICLE",
            "UNAUTHORIZED CONTROL VEHICLE",
            "RESIDENTIAL ENTRY",
            "VEHICLE THEFT",
            "COMPUTER HACKING",
            "CONSUMER PRODUCT TAMPERING",
            "MALICIOUS MISCHIEF",
            "PEEPING TOM",
            "UNAUTHORIZED CNTRL MTR VEHICLE",
            "UNAUTHORIZED CONTROL",
            "POSS STOLEN PROPERTY",
            "THEFT, VEHICLE",
            "RECEIVE/POSS STOLEN PROPERTY",
            "CUSTODIAL INTERFERENCE",
        ],
    ),
    (
        "drug_alcohol",
        [
            "CONT SUB",
            "NARCOTICS",
            "OPERATING WHILE INTOXICATED",
            "DRIVING UNDER INFLUENCE",
            "DUI ",
            "DUI ALCOHOL",
            "ALCOHOL OFFENSE",
            "MINOR CONSUMING",
            "SNIFFING/INHALING",
        ],
    ),
    (
        "public_order",
        [
            "HARASSMENT",
            "DISORDERLY CONDUCT",
            "VIOLATION RESTRAINING ORDER",
            "RESISTING",
            "OBSTRUCTING JUSTICE",
            "CRIMINAL RECKLESSNESS",
            "FALSE INFORMATION",
            "FALSE IDENTITY",
            "EXTORTION",
            "PROSTITUTION",
            "PROMOTING PROSTITUTION",
            "SEX OFFENDER REGISTRATION VIOL",
            "CURFEW OR LOITERING",
            "VAGRANCY",
            "FIREWORKS",
            "CHILD NEGLECT",
            "CHILD ABUSE",
            "ENDNGRD PERS NEGLECT/EXPLOITA",
            "FAILURE TO APPEAR",
            "ASSISTING A CRIMINAL",
            "CORRUPT BUSINESS INFLUENCE",
            "GENERAL VICE PROBLEM",
            "OBSCENE MATERIAL",
            "INDECENT EXPOSURE",
        ],
    ),
    (
        "vehicle_related",
        [
            "HIT SKIP",
            "RECKLESS DRIVING",
            "DRIVING WHILE SUSPENDED",
        ],
    ),
]
INCIDENT_RULES = [
    (
        "violent",
        [
            "SHOTS FIRED",
            "SHOOTING",
            "THREATS",
            "TX THREATS",
            "BATTERY",
            "FIGHT",
            "ARMED ROB",
            "RAPE",
            "MOLESTING",
            "KIDNAPPING",
            "CUTTING/STAB",
            "STRONG ARM",
        ],
    ),
    (
        "property",
        [
            "THEFT",
            "BURGLARY",
            "STOLEN VEHIC",
            "VANDALISM",
            "VAND VEH",
            "IP BURG I/P",
            "IP THEFT I/P",
            "IP VANDALISM",
            "U UNAUTHORIZE",
            "SHOPLIFTER",
            "INDECENT",
        ],
    ),
    ("drug_alcohol", ["NARCOTICS", "DUI"]),
    ("vehicle_related", ["RECKLESS DRI", "HS HIT SKIP", "HS PI HITSKIP"]),
    ("public_order", ["HARASSMENT", "N CHILD NEGLE"]),
]


def ensure_output_dirs() -> None:
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    TABLES_DIR.mkdir(parents=True, exist_ok=True)


def normalize_text(value: object) -> str:
    if pd.isna(value):
        return ""
    return " ".join(str(value).upper().strip().split())


def clean_string_columns(frame: pd.DataFrame) -> pd.DataFrame:
    for column in frame.columns:
        if frame[column].dtype == object:
            frame[column] = frame[column].replace(r"^\s*$", pd.NA, regex=True)
            frame[column] = frame[column].astype("string").str.strip()
    return frame


def classify_from_text(text: object) -> tuple[str, str] | None:
    if not text or pd.isna(text):
        return None

    normalized = str(text).upper()
    if any(term in normalized for term in EXCLUDE_TERMS):
        return None

    for category, patterns in OFFENSE_RULES:
        for pattern in patterns:
            if pattern in normalized:
                return category, normalized
    return None


def classify_from_incident(text: str) -> tuple[str, str] | None:
    normalized = str(text or "").upper()
    for category, patterns in INCIDENT_RULES:
        if any(pattern in normalized for pattern in patterns):
            return category, normalized
    return None


def corridor_from_address(address: object) -> str | None:
    if pd.isna(address):
        return None

    cleaned = re.sub(r"\s+", " ", str(address).upper().strip())
    if "&" in cleaned:
        parts = sorted(part.strip() for part in cleaned.split("&") if part.strip())
        return " & ".join(parts)

    cleaned = re.sub(r"^\d+[A-Z-]*\s+", "", cleaned)
    cleaned = re.sub(r"\b(APT|LOT|RM|UNIT|TRLR|TRAILER|STE|SPC|#)\b.*$", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned or None


def load_crime_data() -> tuple[pd.DataFrame, dict[str, float]]:
    raw = pd.read_csv(RAW_DATA, low_memory=False)
    raw = clean_string_columns(raw)
    raw["When reported"] = pd.to_datetime(raw["When reported"], errors="coerce")
    raw["Occurred after"] = pd.to_datetime(raw["Occurred after"], errors="coerce")
    raw["Occurred before"] = pd.to_datetime(
        raw["Occurred before"].replace(r"\*+", pd.NA, regex=True),
        errors="coerce",
    )

    raw = raw[raw["When reported"].dt.year == 2023].copy()
    fort_wayne_mask = raw["City"].fillna("").eq("FORT WAYNE")
    scope = {
        "raw_rows_2023": float(len(raw)),
        "fort_wayne_rows_2023": float(fort_wayne_mask.sum()),
        "fort_wayne_pct_of_all_rows": round(fort_wayne_mask.mean() * 100, 2),
    }
    df = raw[fort_wayne_mask].copy()

    df["Incident nature clean"] = (
        df["Incident nature"]
        .astype("string")
        .str.extract(r"([A-Za-z\s/]+)", expand=False)
        .map(normalize_text)
    )

    offense_lookup = pd.read_csv(OFFENSE_CODES)
    offense_lookup = clean_string_columns(offense_lookup)
    offense_map = dict(zip(offense_lookup["ABBR"], offense_lookup["DESC"]))

    for column in ["Offense code", "Offense code.1", "Offense code.2"]:
        df[column] = df[column].astype("string").str.strip()
        df[f"{column}_desc"] = df[column].map(offense_map)

    categories: list[str | None] = []
    matched_offenses: list[str | None] = []
    match_sources: list[str | None] = []

    offense_triplets = df[
        ["Offense code_desc", "Offense code.1_desc", "Offense code.2_desc"]
    ].itertuples(index=False, name=None)

    for offense_descriptions, incident_label in zip(
        offense_triplets, df["Incident nature clean"], strict=False
    ):
        hit = None
        for source_index, offense_text in enumerate(offense_descriptions):
            hit = classify_from_text(offense_text)
            if hit:
                categories.append(hit[0])
                matched_offenses.append(hit[1])
                match_sources.append(f"Offense code {source_index + 1}")
                break

        if hit:
            continue

        incident_hit = classify_from_incident(incident_label)
        if incident_hit:
            categories.append(incident_hit[0])
            matched_offenses.append(incident_hit[1])
            match_sources.append("Incident nature")
        else:
            categories.append(None)
            matched_offenses.append(None)
            match_sources.append(None)

    df["crime_category"] = categories
    df["matched_offense"] = matched_offenses
    df["match_source"] = match_sources
    df = df[df["crime_category"].notna()].copy()

    df["event_time"] = df["Occurred after"].where(
        df["Occurred after"].notna(),
        df["When reported"],
    )
    df["date"] = df["event_time"].dt.floor("D")
    df["month"] = df["event_time"].dt.month
    df["month_name"] = df["event_time"].dt.month_name()
    df["day_name"] = df["event_time"].dt.day_name()
    df["hour"] = df["event_time"].dt.hour
    df["season"] = df["month"].map(SEASON_MAP)
    df["weekend"] = df["day_name"].isin(["Friday", "Saturday", "Sunday"])
    df["late_night"] = df["hour"].isin(LATE_NIGHT_HOURS)
    df["report_lag_hours"] = (
        df["When reported"] - df["Occurred after"]
    ).dt.total_seconds() / 3600
    df["corridor"] = df["Incident address"].map(corridor_from_address)

    scope["crime_rows_2023"] = float(len(df))
    scope["crime_pct_of_fort_wayne_rows"] = round(len(df) / scope["fort_wayne_rows_2023"] * 100, 2)
    return df, scope


def export_tables(crime: pd.DataFrame, scope: dict[str, float]) -> dict[str, pd.DataFrame]:
    city_scope = pd.DataFrame([scope])

    category_summary = (
        crime.groupby("crime_category")
        .agg(
            incidents=("crime_category", "size"),
            weekend_pct=("weekend", lambda s: round(s.mean() * 100, 1)),
            late_night_pct=("late_night", lambda s: round(s.mean() * 100, 1)),
        )
        .reindex(CATEGORY_ORDER)
    )
    category_summary["share_pct"] = (
        category_summary["incidents"] / category_summary["incidents"].sum() * 100
    ).round(1)

    monthly_summary = crime.groupby("month").size().rename("incidents").to_frame()
    monthly_summary["month_name"] = [calendar.month_name[month] for month in monthly_summary.index]
    monthly_summary["days_in_month"] = monthly_summary.index.map(
        lambda month: calendar.monthrange(2023, month)[1]
    )
    monthly_summary["incidents_per_day"] = (
        monthly_summary["incidents"] / monthly_summary["days_in_month"]
    ).round(2)

    season_summary = (
        pd.crosstab(crime["season"], crime["crime_category"])
        .reindex(SEASON_ORDER)
        .reindex(columns=CATEGORY_ORDER)
    )

    day_summary = (
        crime.groupby("day_name").size().rename("incidents").reindex(DAY_ORDER).to_frame()
    )
    hour_summary = crime.groupby("hour").size().rename("incidents").reindex(range(24)).to_frame()

    top_offenses = (
        crime.groupby(["crime_category", "matched_offense"])
        .size()
        .rename("incidents")
        .reset_index()
        .sort_values(["crime_category", "incidents"], ascending=[True, False])
    )

    top_area_codes = (
        crime.groupby(["Area location code", "crime_category"])
        .size()
        .rename("incidents")
        .reset_index()
    )
    top_area_codes_total = (
        crime["Area location code"].value_counts().rename_axis("Area location code").reset_index(name="incidents")
    )
    top_corridors_total = (
        crime["corridor"].value_counts().rename_axis("corridor").reset_index(name="incidents")
    )

    violence_share_by_corridor = (
        crime.groupby("corridor")
        .agg(
            total=("crime_category", "size"),
            violent=("crime_category", lambda s: int((s == "violent").sum())),
            property=("crime_category", lambda s: int((s == "property").sum())),
        )
        .query("total >= 60")
        .assign(
            violent_share=lambda frame: frame["violent"] / frame["total"],
            violent_ratio=lambda frame: frame["violent_share"]
            / (crime["crime_category"].eq("violent").mean()),
        )
        .sort_values(["violent_ratio", "violent"], ascending=[False, False])
    )

    anomalies = crime.groupby("date").size().rename("incidents").to_frame()
    anomalies["rolling_7d"] = anomalies["incidents"].rolling(
        7, center=True, min_periods=3
    ).mean()
    anomalies["residual"] = anomalies["incidents"] - anomalies["rolling_7d"]
    anomalies["residual_z"] = (
        anomalies["residual"] - anomalies["residual"].mean()
    ) / anomalies["residual"].std()
    anomalies = anomalies.sort_values("residual_z", ascending=False)

    lag_summary = crime.copy()
    lag_summary = lag_summary[
        lag_summary["report_lag_hours"].between(0, 24 * 60, inclusive="both")
    ]
    lag_summary = (
        lag_summary.groupby("crime_category")
        .agg(
            within_1h_pct=("report_lag_hours", lambda s: round((s <= 1).mean() * 100, 1)),
            within_24h_pct=("report_lag_hours", lambda s: round((s <= 24).mean() * 100, 1)),
            over_7d_pct=("report_lag_hours", lambda s: round((s > 24 * 7).mean() * 100, 1)),
            median_hours=("report_lag_hours", lambda s: round(s.median(), 2)),
            incidents=("report_lag_hours", "size"),
        )
        .reindex(CATEGORY_ORDER)
    )

    exported = {
        "city_scope": city_scope,
        "category_summary": category_summary.reset_index(),
        "monthly_summary": monthly_summary.reset_index(),
        "season_summary": season_summary.reset_index(),
        "day_summary": day_summary.reset_index(),
        "hour_summary": hour_summary.reset_index(),
        "top_offenses": top_offenses,
        "top_area_codes": top_area_codes,
        "top_area_codes_total": top_area_codes_total,
        "top_corridors_total": top_corridors_total,
        "violence_share_by_corridor": violence_share_by_corridor.reset_index(),
        "daily_anomalies": anomalies.reset_index(),
        "lag_summary": lag_summary.reset_index(),
    }

    for name, table in exported.items():
        table.to_csv(TABLES_DIR / f"{name}.csv", index=False)

    return exported


def annotate_bar_values(ax: plt.Axes, fmt: str = "{:,.0f}") -> None:
    for patch in ax.patches:
        value = patch.get_width() if ax.get_xlim()[1] > ax.get_ylim()[1] else patch.get_height()
        if patch.get_width() > patch.get_height():
            ax.text(
                patch.get_width() + max(ax.get_xlim()[1] * 0.01, 1),
                patch.get_y() + patch.get_height() / 2,
                fmt.format(value),
                va="center",
                fontsize=8,
            )
        else:
            ax.text(
                patch.get_x() + patch.get_width() / 2,
                patch.get_height() + max(ax.get_ylim()[1] * 0.01, 1),
                fmt.format(value),
                ha="center",
                fontsize=8,
            )


def plot_category_distribution(crime: pd.DataFrame) -> None:
    summary = crime["crime_category"].value_counts().reindex(CATEGORY_ORDER)
    plot_data = pd.DataFrame(
        {
            "category": [CATEGORY_LABELS[category] for category in summary.index],
            "incidents": summary.values,
        }
    )
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(
        data=plot_data,
        x="category",
        y="incidents",
        hue="category",
        palette=[CATEGORY_COLORS[category] for category in summary.index],
        legend=False,
        ax=ax,
    )
    ax.set_title("Fort Wayne Crime Incidents by Category (2023)")
    ax.set_xlabel("")
    ax.set_ylabel("Incidents")
    for index, value in enumerate(summary.values):
        share = value / len(crime) * 100
        ax.text(index, value + 120, f"{value:,}\n{share:.1f}%", ha="center", fontsize=9)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "crime_category_distribution.png", dpi=300)
    plt.close(fig)


def plot_monthly_per_day(crime: pd.DataFrame) -> None:
    monthly = crime.groupby("month").size().rename("incidents").to_frame()
    monthly["month_name"] = [calendar.month_abbr[month] for month in monthly.index]
    monthly["incidents_per_day"] = [
        count / calendar.monthrange(2023, month)[1]
        for month, count in monthly["incidents"].items()
    ]
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x="month_name", y="incidents_per_day", data=monthly, color="#355070", ax=ax)
    ax.set_title("Average Daily Crime Incidents by Month")
    ax.set_xlabel("")
    ax.set_ylabel("Incidents per day")
    for index, value in enumerate(monthly["incidents_per_day"]):
        ax.text(index, value + 0.8, f"{value:.1f}", ha="center", fontsize=8)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "monthly_crime_rate.png", dpi=300)
    plt.close(fig)


def plot_daily_trend(crime: pd.DataFrame) -> None:
    daily = crime.groupby("date").size().rename("incidents").to_frame()
    daily["rolling_7d"] = daily["incidents"].rolling(7, min_periods=3).mean()
    daily["rolling_centered"] = daily["incidents"].rolling(7, center=True, min_periods=3).mean()
    daily["residual"] = daily["incidents"] - daily["rolling_centered"]
    daily["residual_z"] = (
        daily["residual"] - daily["residual"].mean()
    ) / daily["residual"].std()

    fig, ax = plt.subplots(figsize=(14, 5))
    ax.plot(daily.index, daily["incidents"], color="#94a1b2", linewidth=1, label="Daily count")
    ax.plot(daily.index, daily["rolling_7d"], color="#b56576", linewidth=2, label="7-day rolling mean")
    ax.set_title("Daily Fort Wayne Crime Counts With Trend Line")
    ax.set_xlabel("")
    ax.set_ylabel("Incidents")

    for date_value, row in daily.sort_values("residual_z", ascending=False).head(5).iterrows():
        ax.scatter(date_value, row["incidents"], color="#355070", s=25)
        ax.annotate(
            date_value.strftime("%b %d"),
            (date_value, row["incidents"]),
            xytext=(0, 8),
            textcoords="offset points",
            ha="center",
            fontsize=8,
        )

    ax.legend(frameon=False)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "daily_crime_trend.png", dpi=300)
    plt.close(fig)


def plot_hour_day_heatmap(crime: pd.DataFrame) -> None:
    heatmap = pd.crosstab(crime["day_name"], crime["hour"]).reindex(DAY_ORDER)
    fig, ax = plt.subplots(figsize=(13, 5))
    sns.heatmap(heatmap, cmap="rocket_r", ax=ax)
    ax.set_title("Crime Heatmap by Day of Week and Hour")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "crime_hour_day_heatmap.png", dpi=300)
    plt.close(fig)


def plot_category_hour_profiles(crime: pd.DataFrame) -> None:
    hourly = pd.crosstab(crime["hour"], crime["crime_category"]).reindex(columns=CATEGORY_ORDER)
    hourly = hourly.divide(hourly.sum(axis=0), axis=1)

    fig, ax = plt.subplots(figsize=(11, 5))
    for category in CATEGORY_ORDER:
        ax.plot(
            hourly.index,
            hourly[category] * 100,
            label=CATEGORY_LABELS[category],
            color=CATEGORY_COLORS[category],
            linewidth=2,
        )

    ax.set_title("Hourly Profile Within Each Crime Category")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Share of category incidents (%)")
    ax.legend(frameon=False, ncol=3)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "crime_category_hour_profiles.png", dpi=300)
    plt.close(fig)


def plot_category_by_season(crime: pd.DataFrame) -> None:
    summary = (
        pd.crosstab(crime["season"], crime["crime_category"])
        .reindex(SEASON_ORDER)
        .reindex(columns=CATEGORY_ORDER)
    )

    fig, ax = plt.subplots(figsize=(9, 5))
    bottom = pd.Series(0, index=summary.index, dtype=float)
    for category in CATEGORY_ORDER:
        ax.bar(
            summary.index,
            summary[category],
            bottom=bottom,
            label=CATEGORY_LABELS[category],
            color=CATEGORY_COLORS[category],
        )
        bottom += summary[category]

    ax.set_title("Crime Categories by Season")
    ax.set_xlabel("")
    ax.set_ylabel("Incidents")
    ax.legend(frameon=False, ncol=3)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "crime_by_season.png", dpi=300)
    plt.close(fig)


def plot_top_corridors(crime: pd.DataFrame) -> None:
    summary = crime["corridor"].value_counts().head(15).sort_values()
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(
        x=summary.values,
        y=summary.index,
        color="#355070",
        ax=ax,
    )
    ax.set_title("Top Crime Corridors or Intersections")
    ax.set_xlabel("Incidents")
    ax.set_ylabel("")
    annotate_bar_values(ax)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "top_corridors.png", dpi=300)
    plt.close(fig)


def plot_violent_share_corridors(crime: pd.DataFrame) -> None:
    corridor_summary = (
        crime.groupby("corridor")
        .agg(
            total=("crime_category", "size"),
            violent=("crime_category", lambda s: int((s == "violent").sum())),
        )
        .query("total >= 60")
        .copy()
    )
    citywide_violent_share = crime["crime_category"].eq("violent").mean()
    corridor_summary["violent_share"] = corridor_summary["violent"] / corridor_summary["total"]
    corridor_summary["violent_ratio"] = corridor_summary["violent_share"] / citywide_violent_share
    corridor_summary = corridor_summary.sort_values(
        ["violent_ratio", "violent"], ascending=[False, False]
    ).head(15)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(
        x=corridor_summary["violent_ratio"],
        y=corridor_summary.index,
        color="#b56576",
        ax=ax,
    )
    ax.axvline(1.0, color="#355070", linestyle="--", linewidth=1)
    ax.set_title("Corridors With the Highest Violent-Crime Concentration")
    ax.set_xlabel("Violent-crime share relative to citywide average")
    ax.set_ylabel("")
    annotate_bar_values(ax, "{:.2f}")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "violent_concentration_corridors.png", dpi=300)
    plt.close(fig)


def write_report_context(crime: pd.DataFrame, tables: dict[str, pd.DataFrame], scope: dict[str, float]) -> None:
    context_lines = [
        "Fort Wayne 2023 crime report context",
        f"Raw 2023 rows in source file: {int(scope['raw_rows_2023']):,}",
        f"Fort Wayne proper rows retained: {int(scope['fort_wayne_rows_2023']):,}",
        f"Fort Wayne share of source file: {scope['fort_wayne_pct_of_all_rows']:.2f}%",
        f"Conservative crime subset rows: {int(scope['crime_rows_2023']):,}",
        f"Crime subset share of Fort Wayne rows: {scope['crime_pct_of_fort_wayne_rows']:.2f}%",
        "",
        "Top anomaly dates by residual z-score:",
    ]
    anomalies = tables["daily_anomalies"].head(10)
    for row in anomalies.itertuples(index=False):
        context_lines.append(
            f"- {row.date:%Y-%m-%d}: {int(row.incidents)} incidents, residual z={row.residual_z:.2f}"
        )
    (OUTPUT_DIR / "report_context.txt").write_text("\n".join(context_lines), encoding="utf-8")


def build_visualizations(crime: pd.DataFrame) -> None:
    sns.set_theme(style="whitegrid")
    plot_category_distribution(crime)
    plot_monthly_per_day(crime)
    plot_daily_trend(crime)
    plot_hour_day_heatmap(crime)
    plot_category_hour_profiles(crime)
    plot_category_by_season(crime)
    plot_top_corridors(crime)
    plot_violent_share_corridors(crime)


def main() -> None:
    ensure_output_dirs()
    crime, scope = load_crime_data()
    tables = export_tables(crime, scope)
    build_visualizations(crime)
    write_report_context(crime, tables, scope)

    print(f"Saved report assets to: {OUTPUT_DIR}")
    print(f"Crime rows retained: {int(scope['crime_rows_2023']):,}")
    print("Category mix:")
    category_summary = tables["category_summary"].set_index("crime_category")
    for category in CATEGORY_ORDER:
        row = category_summary.loc[category]
        print(
            f"  {CATEGORY_LABELS[category]}: {int(row['incidents']):,} "
            f"({row['share_pct']:.1f}%)"
        )


if __name__ == "__main__":
    main()
