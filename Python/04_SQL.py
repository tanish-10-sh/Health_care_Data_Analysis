import sqlite3
import pandas as pd

# connect database file kholta hai, na ho to bana deta hai.
# to_sql CSV ke data ko patients naam ki table bana deta hai.
con = sqlite3.connect('Health_care/Dataset/healthcare.db')

pd.read_csv(
    'Health_care/Dataset/healthcare_clean.csv',   # .db nahi, .csv
    parse_dates=['admission_date']
).to_sql('patients', con, if_exists='replace', index=False)   # patient -> patients
# Queries likhna

queries = {
    'Total admisssion': 'SELECT COUNT(*) AS total FROM patients',
    'Top diseases': '''SELECT disease, COUNT(*) AS cases FROM patients
        GROUP BY disease ORDER BY cases DESC''',
    'Age and disease': '''SELECT age_group, disease, COUNT(*) AS cases FROM patients
        GROUP BY age_group, disease ORDER BY age_group, cases DESC''',
    'Gender and disease': '''SELECT gender, disease, COUNT(*) AS cases FROM patients
        GROUP BY gender, disease''',
    'Monthly admissions': '''SELECT strftime('%Y-%m', admission_date) AS month,
        COUNT(*) AS admissions FROM patients GROUP BY month ORDER BY month''',
    'Average stay': '''SELECT disease, ROUND(AVG(length_of_stay), 2) AS avg_days
        FROM patients GROUP BY disease ORDER BY avg_days DESC''',
    'Emergency percent': '''SELECT disease,
        ROUND(100.0 * SUM(admission_type = 'Emergency') / COUNT(*), 1) AS emergency_pct
        FROM patients GROUP BY disease'''
}

for name,q in queries.items():
    print('---',name,'---')
    print(pd.read_sql(q,con).to_string(index=False))
con.close()