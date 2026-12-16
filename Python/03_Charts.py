import os
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(
    "Health_Care/Dataset/healthcare_clean.csv",
    parse_dates=["admission_date", "discharge_date"],
)
os.makedirs("Health_Care/Charts", exist_ok=True)

fig, axes = plt.subplots(2, 3, figsize=(18, 10))

# 1. Disease-wise Admissions
df["disease"].value_counts().plot(kind="bar", ax=axes[0, 0])
axes[0, 0].set_title("Disease-wise Admissions")
axes[0, 0].set_xlabel("")
axes[0, 0].tick_params(axis="x", rotation=30)

# 2. Age-wise Disease (Stacked)
pd.crosstab(df["age_group"], df["disease"]).plot(
    kind="bar", stacked=True, ax=axes[0, 1]
)
axes[0, 1].set_title("Age-wise Disease")
axes[0, 1].set_xlabel("")
axes[0, 1].tick_params(axis="x", rotation=0)
axes[0, 1].legend(title="Disease", fontsize=8, title_fontsize=8)

# 3. Gender-wise Disease
pd.crosstab(df["disease"], df["gender"]).plot(kind="bar", ax=axes[0, 2])
axes[0, 2].set_title("Gender-wise Disease")
axes[0, 2].set_xlabel("")
axes[0, 2].tick_params(axis="x", rotation=30)

# 4. Monthly Admissions
monthly_adm = df.groupby(df["admission_date"].dt.to_period("M")).size()
monthly_adm.index = monthly_adm.index.astype(str)
monthly_adm.plot(kind="line", marker="o", ax=axes[1, 0])
axes[1, 0].set_title("Monthly Admissions")
axes[1, 0].set_xlabel("")
axes[1, 0].tick_params(axis="x", rotation=45)

# 5. Monthly Discharges
monthly_dis = df.groupby(df["discharge_date"].dt.to_period("M")).size()
monthly_dis.index = monthly_dis.index.astype(str)
monthly_dis.plot(kind="line", marker="o", ax=axes[1, 1])
axes[1, 1].set_title("Monthly Discharges")
axes[1, 1].set_xlabel("")
axes[1, 1].tick_params(axis="x", rotation=45)

# 6. Average Stay (days) 
df.groupby("disease")["length_of_stay"].mean().sort_values().plot(
    kind="barh", ax=axes[1, 2]
)
axes[1, 2].set_title("Average Stay (days)")
axes[1, 2].set_ylabel("")

plt.tight_layout()
plt.savefig("Health_Care/Charts/all_charts.png", dpi=150)
plt.show()
plt.close()