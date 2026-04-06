import pandas as pd 
df = pd.read_csv("student_dataset_100rows.csv")

df['Tuoi'].fillna(df['Tuoi'].mean(), inplace=True) 

Q1 = df['Tuoi'].quantile(0.25) 
Q3 = df['Tuoi'].quantile(0.75) 
IQR = Q3 - Q1
lower = int(Q1 - 1.5 * IQR)
upper = int(Q3 + 1.5 * IQR)
outliers = df[(df['Tuoi'] < lower) | (df['Tuoi'] > upper)] 
df.loc[df['Tuoi'] > upper, 'Tuoi'] = upper
df.loc[df['Tuoi'] < lower, 'Tuoi'] = lower

df = df[df['Luong'] >= 0]

Q1 = df['Luong'].quantile(0.25) 
Q3 = df['Luong'].quantile(0.75) 
IQRL = Q3 - Q1
lower = int(Q1 - 1.5 * IQR) 
upper = int(Q3 + 1.5 * IQR) 
outliers = df[(df['Luong'] < lower) | (df['Luong'] > upper)] 
df.loc[df['Luong'] > upper, 'Luong'] = upper
df.loc[df['Luong'] < lower, 'Luong'] = lower

mapping = { 
    'Male':'Nam',
    'Female':'Nữ'
}
df['GioiTinh'] = df['GioiTinh'].str.lower().map(mapping) 


df.to_csv('student_dataset_100rows_cleaned.csv', index=False) 