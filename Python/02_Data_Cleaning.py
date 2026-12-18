import pandas as pd
import numpy as np

# Dates CSV mein text jaisi hoti hain. parse_dates unhe asli date banata hai, taaki minus kar sakein.
df = pd.read_csv('Health_Care\Dataset\healthcare_raw.csv', parse_dates=['admission_date','discharge_date'])
print(df.isna().sum())
# Duplicate hatana
# Ek record do baar ho to ginti galat hoti hai. admission_id har row mein alag hai, isliye use chhod kar compare karte hain.

same = df.columns.drop('admission_id')
print('Duplicates : ',df.duplicated(subset=same).sum())
df = df.drop_duplicates(subset=same)

# Gender ek jaisa karna
# male,  Male aur MALE computer ke liye alag hain. strip extra space hatata hai, title pehla akshar bada karta hai, aur fillna khaali jagah bharta hai.
df['gender'] = df['gender'].str.strip().str.title().fillna('Unknown')

# Khaali age bharna
# Median yaani beech wali value. Ispar bahut badi ya chhoti values ka asar kam hota hai.
df['age'] = df['age'].fillna(df['age'].median()).astype(int)

# Galat values hatana and
# Bill negative nahi ho sakta, aur discharge admission se pehle nahi ho sakta.
df=df[df['bill_amount'] >= 0]
df=df[df['discharge_date']>= df['admission_date']].copy()

# Naye columns banana
# length_of_stay batata hai patient kitne din raha. pd.cut umar ko groups mein baantta hai.
df['length_of_stay'] = (df['discharge_date'] - df['admission_date']).dt.days
df['age_group']=pd.cut(df['age'],bins=[0,17,35,50,65,120],labels=['0-17','18-35','36-50','51-65','66+'])

# 7 din se zyada rukne wale = Long, baaki = Short
df['stay_type'] = np.where(df['length_of_stay'] > 7, 'Long', 'Short')

print('Average stay:', np.mean(df['length_of_stay']))
print('Median age:', np.median(df['age']))
print('Sabse bada bill:', np.max(df['bill_amount']))
print('Bill std deviation:', np.std(df['bill_amount']))

# Save aur check
df.to_csv('Health_Care\Dataset\healthcare_clean.csv',index=False)
print(df.shape)
print(df.isna().sum())
print("Data Clean Finished")