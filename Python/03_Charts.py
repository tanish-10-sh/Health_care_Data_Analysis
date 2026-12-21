
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv(
    "Health_Care/Dataset/healthcare_clean.csv",
    parse_dates=["admission_date", "discharge_date"]
)

os.makedirs("Health_Care/Charts", exist_ok=True)

sns.set_theme(style="whitegrid", font_scale=0.9)

# Dashboard Layout
fig, axes = plt.subplots(2, 3, figsize=(20, 12))

fig.suptitle(
    "HEALTHCARE DATA ANALYSIS DASHBOARD",
    fontsize=22,
    fontweight="bold",
    y=1.02
)

# 1. Disease-wise Admissions - Horizontal Bar
disease = df["disease"].value_counts()

sns.barplot(
    x=disease.values,
    y=disease.index,
    ax=axes[0, 0]
)

axes[0, 0].set_title("Disease-wise Admissions", fontweight="bold")
axes[0, 0].set_xlabel("Number of Patients")
axes[0, 0].set_ylabel("Disease")

# 2. Age Group Distribution - Donut Chart
age = df["age_group"].value_counts()

axes[0, 1].pie(
    age.values,
    labels=age.index,
    autopct="%1.1f%%",
    startangle=90,
    wedgeprops={"width": 0.4}
)

axes[0, 1].set_title("Age Group Distribution", fontweight="bold")

# 3. Gender-wise Disease - Grouped Bar
gender_data = pd.crosstab(df["disease"], df["gender"])

gender_data.plot(
    kind="bar",
    ax=axes[0, 2],
    width=0.75
)

axes[0, 2].set_title("Gender-wise Disease", fontweight="bold")
axes[0, 2].set_xlabel("Disease")
axes[0, 2].set_ylabel("Patients")
axes[0, 2].tick_params(axis="x", rotation=25)
axes[0, 2].legend(title="Gender")

# 4. Monthly Admissions - Line Chart
monthly_adm = (
    df.dropna(subset=["admission_date"])
      .groupby(df["admission_date"].dt.to_period("M"))
      .size()
)

monthly_adm.index = monthly_adm.index.astype(str)

axes[1, 0].plot(
    monthly_adm.index,
    monthly_adm.values,
    marker="o",
    linewidth=2
)

axes[1, 0].set_title("Monthly Admissions Trend", fontweight="bold")
axes[1, 0].set_xlabel("Month")
axes[1, 0].set_ylabel("Admissions")
axes[1, 0].tick_params(axis="x", rotation=45)

# 5. Monthly Discharges - Area Chart
monthly_dis = (
    df.dropna(subset=["discharge_date"])
      .groupby(df["discharge_date"].dt.to_period("M"))
      .size()
)

monthly_dis.index = monthly_dis.index.astype(str)

axes[1, 1].fill_between(
    range(len(monthly_dis)),
    monthly_dis.values,
    alpha=0.3
)

axes[1, 1].plot(
    range(len(monthly_dis)),
    monthly_dis.values,
    marker="o",
    linewidth=2
)

axes[1, 1].set_xticks(range(len(monthly_dis)))
axes[1, 1].set_xticklabels(
    monthly_dis.index,
    rotation=45
)

axes[1, 1].set_title("Monthly Discharges Trend", fontweight="bold")
axes[1, 1].set_xlabel("Month")
axes[1, 1].set_ylabel("Discharges")

# 6. Average Length of Stay - Horizontal Bar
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

axes[1, 2].set_title("Average Hospital Stay", fontweight="bold")
axes[1, 2].set_xlabel("Average Days")
axes[1, 2].set_ylabel("Disease")

# Final Layout
plt.tight_layout()

plt.savefig(
    "Health_Care/Charts/Healthcare_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Healthcare Dashboard Created Successfully!")
