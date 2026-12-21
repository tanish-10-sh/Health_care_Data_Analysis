
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates

# =====================================
# 1. LOAD DATASET
# =====================================

df = pd.read_csv(
    "Dataset\healthcare_clean.csv",
    parse_dates=["admission_date", "discharge_date"]
)

os.makedirs("Health_Care/Charts", exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook")

# Professional color palette
sns.set_palette("Set2")


# 2. DASHBOARD LAYOUT - 5 GRAPHS

fig = plt.figure(figsize=(20, 12))

gs = fig.add_gridspec(
    2, 6,
    hspace=0.40,
    wspace=0.35
)

# First row: 2 centered graphs
# Second row: 3 graphs

axes = [
    [
        fig.add_subplot(gs[0, 1:3]),
        fig.add_subplot(gs[0, 3:5]),
        None
    ],
    [
        fig.add_subplot(gs[1, 0:2]),
        fig.add_subplot(gs[1, 2:4]),
        fig.add_subplot(gs[1, 4:6])
    ]
]

fig.suptitle(
    "HEALTHCARE DATA ANALYTICS DASHBOARD",
    fontsize=23,
    fontweight="bold",
    y=0.98
)


# =====================================
# 3. DISEASE ANALYSIS
# =====================================

disease = df["disease"].value_counts().sort_values()

sns.barplot(
    x=disease.values,
    y=disease.index,
    ax=axes[0, 0]
)

axes[0, 0].set_title(
    "Disease-wise Patient Admissions",
    fontsize=14,
    fontweight="bold"
)

axes[0, 0].set_xlabel("Number of Patients")
axes[0, 0].set_ylabel("Disease")

for i, value in enumerate(disease.values):
    axes[0, 0].text(
        value, i,
        f" {value:,}",
        va="center",
        fontsize=9
    )

# =====================================
# 4. AGE GROUP ANALYSIS
# =====================================

age = df["age_group"].value_counts()

sns.barplot(
    x=age.index,
    y=age.values,
    ax=axes[0, 1]
)

axes[0, 1].set_title(
    "Patient Distribution by Age Group",
    fontsize=14,
    fontweight="bold"
)

axes[0, 1].set_xlabel("Age Group")
axes[0, 1].set_ylabel("Number of Patients")

for i, value in enumerate(age.values):
    axes[0, 1].text(
        i, value,
        f"{value:,}",
        ha="center",
        va="bottom",
        fontsize=9
    )


# =====================================
# 6. GENDER VS DISEASE
# =====================================

gender_disease = pd.crosstab(
    df["disease"],
    df["gender"]
)

gender_disease.plot(
    kind="barh",
    ax=axes[1, 0],
    width=0.7
)

axes[1, 0].set_title(
    "Disease Distribution by Gender",
    fontsize=14,
    fontweight="bold"
)

axes[1, 0].set_xlabel("Number of Patients")
axes[1, 0].set_ylabel("Disease")

axes[1, 0].legend(
    title="Gender",
    fontsize=9
)

# =====================================
# 7. MONTHLY ADMISSIONS VS DISCHARGES
# =====================================

admissions = (
    df.dropna(subset=["admission_date"])
      .groupby(
          df.dropna(subset=["admission_date"])
          ["admission_date"].dt.to_period("M")
      )
      .size()
)

discharges_df = df.dropna(subset=["discharge_date"])

discharges = (
    discharges_df.groupby(
        discharges_df["discharge_date"].dt.to_period("M")
    ).size()
)

monthly = pd.concat(
    [
        admissions.rename("Admissions"),
        discharges.rename("Discharges")
    ],
    axis=1
).fillna(0).sort_index()

monthly.index = monthly.index.to_timestamp()

axes[1, 1].plot(
    monthly.index,
    monthly["Admissions"],
    marker="o",
    linewidth=2,
    label="Admissions"
)

axes[1, 1].plot(
    monthly.index,
    monthly["Discharges"],
    marker="s",
    linewidth=2,
    label="Discharges"
)

axes[1, 1].set_title(
    "Monthly Admissions vs Discharges",
    fontsize=14,
    fontweight="bold"
)

axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Number of Patients")

axes[1, 1].xaxis.set_major_locator(
    mdates.MonthLocator(interval=3)
)

axes[1, 1].xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

axes[1, 1].tick_params(
    axis="x",
    rotation=35
)

axes[1, 1].legend()

# =====================================
# 8. AVERAGE HOSPITAL STAY
# =====================================

stay = (
    df.groupby("disease")["length_of_stay"]
      .mean()
      .sort_values()
)

sns.barplot(
    x=stay.values,
    y=stay.index,
    ax=axes[1, 2]
)

axes[1, 2].set_title(
    "Average Hospital Stay by Disease",
    fontsize=14,
    fontweight="bold"
)

axes[1, 2].set_xlabel("Average Stay (Days)")
axes[1, 2].set_ylabel("Disease")

for i, value in enumerate(stay.values):
    axes[1, 2].text(
        value, i,
        f" {value:.2f}",
        va="center",
        fontsize=9
    )



# FINAL FORMATTING

for row in axes:
    for ax in row:
        if ax is not None:
            ax.grid(False)

plt.tight_layout(
    pad=3,
    h_pad=3,
    w_pad=3,
    rect=[0, 0, 1, 0.95]
)

plt.savefig(
    "Health_Care/Charts/Healthcare_Dashboard.png",
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()
plt.close()

print("Healthcare Dashboard Created Successfully!")
