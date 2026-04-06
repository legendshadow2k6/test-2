import pandas as pd
import numpy as np
df = pd.read_csv("customers_cleaned.csv")

#Chuẩn hóa điểm(score) 0->1 
from sklearn.preprocessing import MinMaxScaler 

scaler = MinMaxScaler() 
df["score"] = scaler.fit_transform(df[["score"]])

#Chuyển dd/MM/YYYY thành YYYY/MM/dd
df['order_date'] = pd.to_datetime(df['order_date'], format='%d/%m/%Y')
df['order_date'] = df['order_date'].dt.strftime('%Y/%m/%d')

#Rời rạc income(Thấp/TB/Cao)
def income_group(income): 
    if income < 10000000: return "Thấp" 
    elif income < 20000000: return "Trung Bình" 
    else: return "Cao"

df["income_group"] = df["income"].apply(income_group)

#Xây dựng thuộc tính mới BMI
df["BMI"] = df["weight"] / (df["height"]/100)**2

#Tổng quát hóa quận
def city_group(city):
    return "TP HCM"

df["city_group"] = df["city"].apply(city_group)

#Tính chi tiêu trung bình trượt 3 lần mua gần nhất
df["TB_Truot"] = df["order_value"].rolling(window=3).mean() 

#Chia tuổi thành nhóm
def age_group(age): 
    if age < 25: return "Trẻ" 
    elif age < 50: return "Trung niên" 
    else: return "Già"

df["age_group"] = df["age"].apply(age_group) 

#Chuẩn hóa thu nhập bằng Min-Max 
from sklearn.preprocessing import MinMaxScaler 
 
scaler = MinMaxScaler() 
df["income_minmax"] = scaler.fit_transform(df[["income"]]) 

print(df)
df.to_csv('customers_cleaned_biendoidulieu.csv', index=False)