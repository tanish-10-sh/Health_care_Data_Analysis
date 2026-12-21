
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR, "Dataset", "healthcare_clean.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "Charts")
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(
    DATA_PATH,
    parse_dates=["admission_date", "discharge_date"]
)

sns.set_theme(style="whitegrid", context="notebook")
sns.set_palette("Set2")

# =====================================
# 2. DASHBOARD LAYOUT
# =====================================

fig, axes = plt.subplots(2, 3, figsize=(20, 12))

fig.suptitle(
    "HEALTHCARE DATA ANALYTICS DASHBOARD",
    fontsize=22,
    fontweight="bold"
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

axes[0, 0].set_title("Disease-wise Patient Admissions",
                     fontsize=13, fontweight="bold")
axes[0, 0].set_xlabel("Number of Patients")
axes[0, 0].set_ylabel("Disease")

for i, value in enumerate(disease.values):
    axes[0, 0].text(value, i, f" {value:,}", va="center")

# =====================================
# 4. AGE GROUP ANALYSIS
# =====================================

age = df["age_group"].value_counts()

sns.barplot(
    x=age.index,
    y=age.values,
    ax=axes[0, 1]
)

axes[0, 1].set_title("Patient Distribution by Age Group",
                     fontsize=13, fontweight="bold")
axes[0, 1].set_xlabel("Age Group")
axes[0, 1].set_ylabel("Number of Patients")

for i, value in enumerate(age.values):
    axes[0, 1].text(i, value, f"{value:,}",
                    ha="center", va="bottom")

# =====================================
# 5. GENDER VS DISEASE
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

axes[1, 0].set_title("Disease Distribution by Gender",
                     fontsize=13, fontweight="bold")
axes[1, 0].set_xlabel("Number of Patients")
axes[1, 0].set_ylabel("Disease")
axes[1, 0].legend(title="Gender", fontsize=9)

# =====================================
# 6. MONTHLY ADMISSIONS VS DISCHARGES
# =====================================

admission_df = df.dropna(subset=["admission_date"])
discharge_df = df.dropna(subset=["discharge_date"])

admissions = admission_df.groupby(
    admission_df["admission_date"].dt.to_period("M")
).size()

discharges = discharge_df.groupby(
    discharge_df["discharge_date"].dt.to_period("M")
).size()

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

axes[1, 1].set_title("Monthly Admissions vs Discharges",
                     fontsize=13, fontweight="bold")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Number of Patients")

axes[1, 1].xaxis.set_major_locator(
    mdates.MonthLocator(interval=3)
)

axes[1, 1].xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

axes[1, 1].tick_params(axis="x", rotation=35)
axes[1, 1].legend()

# =====================================
# 7. AVERAGE HOSPITAL STAY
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

axes[1, 2].set_title("Average Hospital Stay by Disease",
                     fontsize=13, fontweight="bold")
axes[1, 2].set_xlabel("Average Stay (Days)")
axes[1, 2].set_ylabel("Disease")

for i, value in enumerate(stay.values):
    axes[1, 2].text(value, i, f" {value:.2f}", va="center")

# =====================================
# 8. REMOVE EMPTY GRAPH
# =====================================

axes[0, 2].axis("off")

# =====================================
# 9. FINAL FORMATTING
# =====================================

for ax in axes.flat:
    if ax.axison:
        ax.grid(axis="y", alpha=0.2)

plt.tight_layout(
    pad=3,
    h_pad=3,
    w_pad=3,
    rect=[0, 0, 1, 0.96]
)

# =====================================
# 10. SAVE COMPLETE DASHBOARD
# =====================================

dashboard_path = os.path.join(
    OUTPUT_DIR,
    "Healthcare_Dashboard.png"
)

plt.savefig(
    dashboard_path,
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

# =====================================
# 11. SAVE ALL 5 GRAPHS SEPARATELY
# =====================================

fig.canvas.draw()
renderer = fig.canvas.get_renderer()

chart_names = [
    "01_Disease_Analysis.png",
    "02_Age_Group_Analysis.png",
    "03_Gender_Disease_Analysis.png",
    "04_Monthly_Admissions_Discharges.png",
    "05_Average_Hospital_Stay.png"
]

chart_axes = [
    axes[0, 0],
    axes[0, 1],
    axes[1, 0],
    axes[1, 1],
    axes[1, 2]
]

for ax, filename in zip(chart_axes, chart_names):

    bbox = ax.get_tightbbox(renderer).transformed(
        fig.dpi_scale_trans.inverted()
    )

    fig.savefig(
        os.path.join(OUTPUT_DIR, filename),
        bbox_inches=bbox.expanded(1.15, 1.2),
        dpi=300,
        facecolor="white"
    )

plt.show()
plt.close()

print("Healthcare Dashboard Created Successfully!")
print("All 5 individual charts saved successfully!")
print("Complete dashboard saved successfully!")
