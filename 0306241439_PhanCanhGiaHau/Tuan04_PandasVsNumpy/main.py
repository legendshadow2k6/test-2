import pandas as pd 
# Tải dữ liệu từ tệp CSV 
df = pd.read_csv("customer_data.csv")
# Kiểm tra thông tin chung về dữ liệu 
#print(df.head())  # 5 dòng đầu
#print(df.tail())  # 5 dòng cuối 
#print(df.info())   # Thông tin cột 
#print(df.describe())# Thống kê 
#print(df.shape)          # (số dòng, số cột) 
#print(df.columns)       # Tên cột 
# Kiểm tra tổng số giá trị thiếu trong mỗi cột 
#print(df.isnull().sum())
# Xóa các hàng chứa bất kỳ giá trị thiếu nào 
df_cleaned = df.dropna() 
# Thay thế các giá trị thiếu bằng một giá trị cụ thể (ví dụ: 0) 
df['Tuổi'].fillna(0, inplace=True) 
# Thay thế các giá trị thiếu bằng một giá trị cụ thể (ví dụ: 0) 
df['Tuổi'].fillna(0, inplace=True) 
# Thay thế các giá trị thiếu bằng giá trị mode 
#df['furnishingstatus'].fillna(df['furnishingstatus'].mode()[0], inplace=True) 
# Xuwr lý các giá trị trống hoặc chuỗi rỗng trong cột 'Tuổi'
#df['Tuổi'] = df['Tuổi'].replace(r'^\s*$', None, regex=True) 
#df['Tuổi'] = df['Tuổi'].fillna("Unknown")


#Binning example
#df['score_bin'] = pd.cut(df['score'], bins=[0, 5, 7, 10])

# Thay noisy bằng giá trị thống kê (mean/median)
#median = df['area'].median() 
#df.loc[df['area'] > 300, 'area'] = median 

#Giới hạn giá trị 
#df['area'] = df['area'].clip(lower=20, upper=300) 

#Làm trơn dữ liệu (Smoothing) 
#df['area_smooth'] = df['area'].rolling(window=3).mean()

#Xóa dữ liệu sai phạm vi 
#Ví dụ: điểm phải từ 0–10 
#df = df[(df['score'] >= 0) & (df['score'] <= 10)] 

#Ví dụ: tuổi phải từ 18–60 
#df = df[(df['Tuổi'] >= 18) & (df['Tuổi'] <= 60)]

#Xóa dữ liệu sai kiểu (chuỗi trong cột số) 
#df['score'] = pd.to_numeric(df['score'], errors='coerce') 
#df.dropna(subset=['score'], inplace=True)
# Lưu dữ liệu đã làm sạch vào tệp CSV mới
df.to_csv('customer_data_cleaned.csv', index=False)   