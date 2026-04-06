#Thêm thư viện pandas & numpy
import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

#Tải dữ liệu từ tệp csv
df = pd.read_csv("0306241439_PhanCanhGiaHau/DeKT/student_scores_raw.csv")

#===========================================
#Phần 1: Làm sạch dữ liệu
#===========================================

#==========Phát hiện dữ liệu thiếu==========
#Kiểm tra tổng giá trị bị thiếu trong mỗi cột
#print(df.isnull().sum())

#Tính tỉ lệ % dữ liệu thiếu
#missing_percent = df.isnull().mean() * 100
#print(missing_percent)

#Liệt kê các dòng có dữ liệu thiếu
#rows_with_missing = df[df.isnull().any(axis=1)]
#print(rows_with_missing)

#==========Xử lý dữ liệu thiếu==============
#Xử lý dữ liệu thiếu với cột age bằng median
df['Age'].fillna(df['Age'].median(), inplace=True)

#Xử lý các dữ liệu score bằng mean
df['Score_Math'].fillna(df['Score_Math'].mean(), inplace=True)
df['Score_English'].fillna(df['Score_English'].mean(), inplace=True)
df['Score_Physics'].fillna(df['Score_Physics'].mean(), inplace=True)

#Xử lý dữ liệu income thiếu bằng mean
df['Income'].fillna(df['Income'].mean(), inplace=True)

#========Phát hiện và xử lý Noisy Data======
#Tuổi từ 17->25
outlier_age = df[(df['Age'] < 17) | (df['Age'] > 25)]
#Các cột Score phải từ 0->10
outlier_score = df[
    (df['Score_Math'] < 0) | (df['Score_Math'] > 10) |
    (df['Score_English'] < 0) | (df['Score_English'] > 10) |
    (df['Score_Physics'] < 0) | (df['Score_Physics'] > 10)
]

#Cột Attendance từ 0->100
outlier_attendance = df[(df['Attendance'] < 0) | (df['Attendance'] > 100)]

#===========Xử lý dữ liệu nhiễu===========
#Loại bỏ dòng có Age < 0 hoặc Age > 100
df = df[(df['Age'] > 0) & (df['Age'] < 100)]

#Với điểm số > 10 thay bằng median
median = df['Score_Math'].median()
df.loc[(df['Score_Math'] > 10), 'Score_Math'] = median

median = df['Score_English'].median()
df.loc[(df['Score_English'] > 10), 'Score_English'] = median

median = df['Score_Physics'].median()
df.loc[(df['Score_Physics'] > 10), 'Score_Physics'] = median

#Cột Attendance không hợp lý thay bằng mean
mean = df['Attendance'].mean()
df.loc[(df['Attendance'] < 0) | (df['Attendance'] > 100), 'Attendance'] = mean

#=========Phát hiên và xử lý Outliers============
#Income trước khi xử lý
income_before = df['Income'].copy()
#Phát hiện ngoại lai bằng IQR
Q1 = df['Income'].quantile(0.25)
Q3 = df['Income'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[(df['Income'] < lower) | (df['Income'] > upper)]

#Vẽ Boxplot để trực quan hóa
#plt.boxplot(df['Income'].dropna())
#plt.title("Boxplot Income")
#plt.ylabel("Income")
#plt.show()

#Liệt kê các giá trị ngoại lai
print(outliers)

#============Xử lý ngoại lai============
median_income = df['Income'].median()
df.loc[(df['Income'] < lower) | (df['Income'] > upper), 'Income'] = median_income
#Income sau khi xử lý
income_after = df['Income']

#So sánh trước và sau khi xử lý
print("BEFORE:")
print(income_before.describe())

print("\nAFTER:")
print(income_after.describe())

#=======Xử lý Inconsistent Data=======
#Gender: chuẩn hóa về 2 giá trị "Nam" hoặc "Nữ"
mapping = {
'nam': 'Nam',
'male': 'Nam',
'm': 'Nam',
'NAM': 'Nam',
'nữ': 'Nữ',
'female': 'Nữ',
'f': 'Nữ',
'nu': 'Nữ',
'F':'Nữ'}
df['Gender'] = df['Gender'].str.lower().map(mapping)

#Grade: chuẩn hóa chữ hoa đầu (Good, Medium, Excellent, Weak) 
#capitalize: chuẩn hóa ở chữ cái đầu chuỗi
df['Grade'] = df['Grade'].str.capitalize()

#City: loại bỏ khoảng trắng thừa
df['City'] = df['City'].str.strip()

#===========Loại bỏ Duplicate Data=========
#Phát hiện các dòng trùng lặp hoàn toàn
df[df.duplicated(keep=False)]

#Phát hiện các dòng trùng theo StudentID (khóa chính)
df.duplicated(subset=['StudentID'])

#Loại bỏ dữ liệu trùng lặp
df.drop_duplicates(subset=['StudentID'], inplace=True)

#Lưu dữ liệu
#df.to_csv('0306241439_PhanCanhGiaHau/DeKT/student_scores_cleaned.csv', index=False)

#===============Phần 2: Biến đổi dữ liệu===============
#Tạo cột Average_Score để tính TB 3 môn
df['Average_Score'] = df[['Score_Math', 'Score_English', 'Score_Physics']].agg('mean', axis=1)

#Tính tổng số sinh viên theo từng City
student_by_city = df.groupby('City').size().reset_index(name='Total_Students')
print(student_by_city)

#Tính điểm trung bình theo từng Grade
avg_by_grade = df.groupby('Grade').agg(
    Avg_Math=('Score_Math', 'mean'),
    Avg_English=('Score_English', 'mean'),
    Avg_Physics=('Score_Physics', 'mean')
)

print(avg_by_grade)

#- Tạo cột Age_Group từ Age:
#  - "Teen" (17-19 tuổi)
#  - "Young Adult" (20-22 tuổi)
#  - "Adult" (23-25 tuổi)

def age_group(age):
    if 17 <= age <= 19:
        return 'Teen'
    elif 20 <= age <= 22:
        return 'Young Adult'
    elif 23 <= age <= 25:
        return 'Adult'

df["Age_Group"] = df["Age"].apply(age_group)

#Tạo cột Income_Level từ Income:
#  - "Low" (< 5,000,000)
#  - "Medium" (5,000,000 - 10,000,000)
#  - "High" (> 10,000,000)

def income_level(income):
    if income < 5000000:
        return 'Low'
    elif income < 10000000:
        return 'Medium'
    elif income >= 10000000:
        return 'High'

df["Income_Level"] = df["Income"].apply(income_level)

#=============Standardization (Z-score)==============
#Chuẩn hóa cột Income theo phương pháp Z-score
#Công thức: z = (x - μ) / σ
scaler = StandardScaler()
df["Income_STD"] = scaler.fit_transform(df[["Income"]])

#Performance_Index = 0.4 × Score_Math + 0.3 × Score_English + 0.3 × Score_Physics
df["Performance_Index"] = 0.4 * df["Score_Math"] + 0.3 * df["Score_English"] + 0.3 * df["Score_Physics"]

print(df)