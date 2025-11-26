import pandas as pd
import numpy as np

data = {
    'name': ['An', 'Bình', 'Châu', 'Dũng'],
    'age': [20, np.nan, 22, 21],
    'score': [8.5, np.nan, 7.0, 9.0],
    'city': ['Hà Nội', 'HCM', np.nan, 'Hà Nội']
}
df = pd.DataFrame(data)

print("=== DataFrame ban đầu ===")
print(df)
print()

print("=== Kiểm tra dữ liệu thiếu (isna()) ===")
print(df.isna())
print()

print("=== Tổng số giá trị thiếu theo cột ===")
print(df.isna().sum())
print()

print("=== Điền dữ liệu thiếu ===")

mean_age = df['age'].mean()
df['age'] = df['age'].fillna(mean_age)
print(f"Age được điền bằng trung bình: {mean_age}")

median_score = df['score'].median()
df['score'] = df['score'].fillna(median_score)
print(f"Score được điền bằng median: {median_score}")

df['city'] = df['city'].fillna('Unknown')
print("City được điền bằng: 'Unknown'")
print()

print("=== DataFrame sau khi điền dữ liệu thiếu ===")
print(df)
print()

df['city'] = df['city'].astype('category')
print("=== Chuyển city sang kiểu category ===")
print(f"Kiểu dữ liệu của city: {df['city'].dtype}")
print(f"Các category: {df['city'].cat.categories.tolist()}")
print()

def classify_score(score):
    if score >= 8.5:
        return 'Good'
    elif score >= 7.0:
        return 'Average'
    else:
        return 'Bad'

df['score_level'] = df['score'].apply(classify_score)
print("=== Tạo cột score_level ===")
print(df[['name', 'score', 'score_level']])
print()

mean_age = df['age'].mean()
std_age = df['age'].std()
df['age_normalized'] = (df['age'] - mean_age) / std_age

print("=== Pipeline chuẩn hóa tuổi ===")
print(f"Mean của age: {mean_age}")
print(f"Std của age: {std_age}")
print(f"Công thức: (age - {mean_age}) / {std_age}")
print()

print("=== DataFrame cuối cùng ===")
print(df)
print()

print("=== Thông tin DataFrame ===")
df.info()
print()

print("=== Kết quả các cột đã xử lý ===")
print(f"age_cleaned: {df['age'].tolist()}")
print(f"score_cleaned: {df['score'].tolist()}")
print(f"city (category): {df['city'].tolist()}")
print(f"score_level: {df['score_level'].tolist()}")
print(f"age_normalized: {df['age_normalized'].tolist()}")
