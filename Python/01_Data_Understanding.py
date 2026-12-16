import pandas as pd

df = pd.read_csv("Health_Care/Dataset/healthcare_dataset.csv")
print(df.head())
print(df.shape)

df = df.rename(
    columns={
        "Age": "age",
        "Gender": "gender",
        "Medical Condition": "disease",
        "Date of Admission": "admission_date",
        "Discharge Date": "discharge_date",
        "Admission Type": "admission_type",
        "Billing Amount": "bill_amount",
    }
)

cols = [
    "age",
    "gender",
    "disease",
    "admission_date",
    "discharge_date",
    "admission_type",
    "bill_amount",
]
df = df[cols]
df.insert(0, "admission_id", range(1, len(df) + 1))

df.to_csv("Health_Care/Dataset/healthcare_raw.csv", index=False)
print("Ban gaya:", df.shape)