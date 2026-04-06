import pandas as pd 
df = pd.read_csv("customer_data.csv")

median = df['Tuổi'].median() 
df.loc[df['Tuổi'] > 100, 'Tuổi'] = median 

df['Tuổi'].fillna(df['Tuổi'].mean(), inplace=True) 


def chuan_hoa_luong(x):
    try:
        if isinstance(x, str):
            x = x.lower().replace("tr", "").replace(",", ".").strip()
            return int(float(x) * 1000000)
        return int(x)
    except:
        return None

df['Lương'] = df['Lương'].apply(chuan_hoa_luong)
df['Lương'] = df['Lương'].astype(int)

df = df[df['Lương'] >= 0]

Q1 = df['Lương'].quantile(0.25) 
Q3 = df['Lương'].quantile(0.75) 
IQR = Q3 - Q1 
lower = Q1 - 1.5 * IQR 
upper = Q3 + 1.5 * IQR
outliers = df[(df['Lương'] < lower) | (df['Lương'] > upper)] 
df.loc[df['Lương'] > upper, 'Lương'] = upper
df.loc[df['Lương'] < lower, 'Lương'] = lower

df['SĐT'] = df['SĐT'].replace(r'^\s*$', None, regex=True) 
df['SĐT'] = df['SĐT'].fillna("Unknown")

mapping = { 
    'nam': 'Male', 
    'male': 'Male', 
    'nữ':'Female',
    'NỮ':'Female',
}
df['Giới tính'] = df['Giới tính'].str.lower().map(mapping) 
df.drop_duplicates(inplace=True) 
df.to_csv('customer_data_cleaned.csv', index=False) 