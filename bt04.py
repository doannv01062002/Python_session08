import pandas as pd
import numpy as np

scores_series = pd.Series([7.5, 8.0, 6.5, 9.0, 8.5], 
                          index=['An', 'Bình', 'Châu', 'Dũng', 'Hà'],
                          name='Điểm')
print("=== Series điểm sinh viên ===")
print(scores_series)
print()

data = {
    'name': ['An', 'Bình', 'Châu', 'Dũng', 'Hà'],
    'age': [20, 21, 22, 20, 23],
    'score': [7.5, 8.0, 6.5, 9.0, 8.5]
}
df = pd.DataFrame(data)
print("=== DataFrame sinh viên ===")
print(df)
print()

print("=== df.info() ===")
df.info()
print()

print("=== df.describe() ===")
print(df.describe())
print()

print("=== Sinh viên có điểm >= 8 ===")
filtered_df = df.loc[df['score'] >= 8]
print(filtered_df)
print()

print("Danh sách sinh viên >= 8 điểm:")
result_list = filtered_df.values.tolist()
for student in result_list:
    print(student)
