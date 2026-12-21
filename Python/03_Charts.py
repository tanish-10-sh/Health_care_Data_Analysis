
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# ---------------------------------
# 1. PATH SETUP
# ---------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "Dataset", "healthcare_clean_modified.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "Charts")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------------------------
# 2. LOAD DATA
# ---------------------------------
df = pd.read_csv(DATA_PATH)

df["admission_date"] = pd.to_datetime(df["admission_date"], errors="coerce")
df["discharge_date"] = pd.to_datetime(df["discharge_date"], errors="coerce")

# ---------------------------------
# 3. MONTHLY DATA
# ---------------------------------
admissions = (
    df.dropna(subset=["admission_date"])
    .set_index("admission_date")
    .resample("MS")
    .size()
)

discharges = (
    df.dropna(subset=["discharge_date"])
    .set_index("discharge_date")
    .resample("MS")
    .size()
)

all_months = pd.date_range(
    start=min(admissions.index.min(), discharges.index.min()),
    end=max(admissions.index.max(), discharges.index.max()),
    freq="MS"
)

admissions = admissions.reindex(all_months, fill_value=0)
discharges = discharges.reindex(all_months, fill_value=0)

# ---------------------------------
# 4. DASHBOARD LAYOUT
# ---------------------------------
fig = plt.figure(figsize=(24, 15))

gs = fig.add_gridspec(
    2, 6,
    height_ratios=[1, 1],
    hspace=0.55,
    wspace=0.85
)

ax1 = fig.add_subplot(gs[0, 0:2])
ax2 = fig.add_subplot(gs[0, 2:4])
ax3 = fig.add_subplot(gs[0, 4:6])

ax4 = fig.add_subplot(gs[1, 0:3])
ax5 = fig.add_subplot(gs[1, 3:6])

fig.suptitle(
    "HEALTHCARE DATA ANALYTICS DASHBOARD",
    fontsize=24,
    fontweight="bold",
    y=0.98
)

# ---------------------------------
# 5. DISEASE-WISE ADMISSIONS
# ---------------------------------
# DISEASE-WISE ADMISSIONS

disease_count = df["disease"].value_counts().sort_values()

bars = ax1.barh(
    disease_count.index,
    disease_count.values,
    color="#70B7A3",
    height=0.65
)

ax1.bar_label(bars, fmt="%.0f", padding=8, fontsize=9)

ax1.set_title("Disease-wise Patient Admissions", fontsize=14, fontweight="bold")
ax1.set_xlabel("Number of Patients")
ax1.set_ylabel("Disease")

ax1.set_xlim(0, disease_count.max() * 1.18)
ax1.tick_params(axis="y", labelsize=10, pad=8)
ax1.grid(axis="x", alpha=0.2)
ax1.set_axisbelow(True)



# AGE GROUP VS DISEASE - GROUPED BAR CHART

age_disease = pd.crosstab(
    df["age_group"],
    df["disease"]
)

colors = {
    "Asthma": "#3498DB",
    "Cancer": "#E74C3C",
    "Obesity": "#2ECC71",
    "Hypertension": "#9B59B6",
    "Diabetes": "#E67E22",
    "Arthritis": "#F1C40F"
}

age_disease = age_disease.reindex(
    ["0-17", "18-35", "36-50", "51-65", "66+"]
)

age_disease.plot(
    kind="bar",
    stacked=False,
    ax=ax2,
    color=[colors.get(col, "#95A5A6") for col in age_disease.columns],
    width=0.65
)

ax2.set_title(
    "Age Group-wise Disease Distribution",
    fontsize=13,
    fontweight="bold",
    pad=12
)

ax2.set_xlabel("Age Group", labelpad=8)
ax2.set_ylabel("Number of Patients")

ax2.tick_params(axis="x", rotation=0, labelsize=9)

# Legend ko graph ke neeche shift karo
ax2.legend(
    title="Disease",
    fontsize=8,
    title_fontsize=9,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.20),
    ncol=3,
    frameon=False
)

ax2.grid(axis="y", alpha=0.2)
ax2.set_axisbelow(True)
ax2.margins(x=0.08)



# ---------------------------------
# 7. MONTHLY ADMISSIONS VS DISCHARGES
# ---------------------------------
ax3.plot(
    admissions.index,
    admissions.values,
    marker="o",
    markersize=3,
    linewidth=2,
    label="Admissions",
    color="#58B99C"
)

ax3.plot(
    discharges.index,
    discharges.values,
    marker="s",
    markersize=3,
    linewidth=2,
    label="Discharges",
    color="#F28B65"
)

ax3.set_title(
    "Monthly Admissions vs Discharges",
    fontsize=14,
    fontweight="bold"
)

ax3.set_xlabel("Year")
ax3.set_ylabel("Number of Patients")

# Year labels ko readable rakho
ax3.xaxis.set_major_locator(mdates.YearLocator(1))
ax3.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

ax3.tick_params(axis="x", rotation=0, labelsize=8)

ax3.legend(
    loc="upper right",
    fontsize=8,
    frameon=True
)

ax3.grid(axis="y", alpha=0.2)
ax3.set_axisbelow(True)
ax3.margins(x=0.05)

# ---------------------------------
# 8. GENDER-WISE DISEASE ANALYSIS
# ---------------------------------
gender_data = pd.crosstab(df["disease"], df["gender"])

gender_data.plot(
    kind="bar",
    ax=ax4,
    color=["#70B7A3", "#F28B65"],
    width=0.75
)

ax4.set_title("Disease Distribution by Gender", fontsize=15, fontweight="bold")
ax4.set_xlabel("Disease")
ax4.set_ylabel("Number of Patients")
ax4.tick_params(axis="x", rotation=0)
ax4.legend(title="Gender")
ax4.grid(axis="y", alpha=0.2)
ax4.set_axisbelow(True)

# ---------------------------------
# 9. AVERAGE HOSPITAL STAY
# ---------------------------------
avg_stay = (
    df.groupby("disease")["length_of_stay"]
    .mean()
    .sort_values()
)

bars = ax5.barh(
    avg_stay.index,
    avg_stay.values,
    color="#70B7A3"
)

ax5.bar_label(bars, fmt="%.2f", padding=4, fontsize=9)
ax5.set_title("Average Hospital Stay by Disease", fontsize=15, fontweight="bold")
ax5.set_xlabel("Average Stay (Days)")
ax5.set_ylabel("Disease")
ax5.grid(axis="x", alpha=0.2)
ax5.set_axisbelow(True)

# ---------------------------------
# 10. SAVE COMPLETE DASHBOARD
# ---------------------------------
dashboard_path = os.path.join(
    OUTPUT_DIR,
    "Healthcare_Dashboard.png"
)

fig.savefig(
    dashboard_path,
    dpi=250,
    bbox_inches="tight",
    facecolor="white"
)

# ---------------------------------
# 11. SAVE INDIVIDUAL CHARTS
# ---------------------------------
charts = [
    (ax1, "01_Disease_Analysis.png"),
    (ax2, "02_Age_Group_Analysis.png"),
    (ax3, "03_Monthly_Admissions_Discharges.png"),
    (ax4, "04_Gender_Disease_Analysis.png"),
    (ax5, "05_Average_Hospital_Stay.png")
]

fig.canvas.draw()
renderer = fig.canvas.get_renderer()

for ax, filename in charts:
    bbox = ax.get_tightbbox(renderer).transformed(
        fig.dpi_scale_trans.inverted()
    )

    fig.savefig(
        os.path.join(OUTPUT_DIR, filename),
        bbox_inches=bbox.expanded(1.12, 1.18),
        dpi=250,
        facecolor="white"
    )

print("All charts saved successfully!")
print("Dashboard:", dashboard_path)

# ---------------------------------
# 12. DISPLAY
# ---------------------------------
plt.show()
plt.close(fig)
