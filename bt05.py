import pandas as pd

print("=== Tạo file students.csv ===")
students_data = {
    'id': [1, 2, 3],
    'name': ['An', 'Binh', 'Chau']
}
students_df = pd.DataFrame(students_data)
students_df.to_csv('students.csv', index=False)
print("Đã tạo file students.csv")
print(students_df)
print()

print("=== Tạo file scores.csv ===")
scores_data = {
    'id': [1, 2, 3],
    'score': [8, 9, 7]
}
scores_df = pd.DataFrame(scores_data)
scores_df.to_csv('scores.csv', index=False)
print("Đã tạo file scores.csv")
print(scores_df)
print()

print("=== Đọc lại các file CSV ===")
students = pd.read_csv('students.csv')
scores = pd.read_csv('scores.csv')
print("Students:")
print(students)
print("\nScores:")
print(scores)
print()

print("=== Merge hai bảng theo ID ===")
merged_df = pd.merge(students, scores, on='id')
print(merged_df)
print()

print("=== Tính toán thống kê điểm ===")
report_df = merged_df.groupby(['id', 'name'])['score'].agg([
    ('score_min', 'min'),
    ('score_max', 'max'),
    ('score_mean', 'mean')
]).reset_index()

print(report_df)
print()

print("=== Lưu kết quả vào report.csv ===")
report_df.to_csv('report.csv', index=False)
print("Đã lưu kết quả vào report.csv")
print()

print("=== Nội dung file report.csv ===")
report_check = pd.read_csv('report.csv')
print(report_check)
