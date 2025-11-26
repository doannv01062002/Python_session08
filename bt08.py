from pathlib import Path
from datetime import datetime
import json
import pandas as pd

logs_dir = Path('logs')
logs_dir.mkdir(exist_ok=True)

print("=== Tạo dữ liệu mẫu ===")
sample_logs = [
    {
        'filename': 'log_2024-01-15.json',
        'data': [
            {'task': 'task1', 'status': 'success', 'duration': 120},
            {'task': 'task2', 'status': 'failed', 'duration': 45},
            {'task': 'task3', 'status': 'success', 'duration': 200}
        ]
    },
    {
        'filename': 'log_2024-01-16.json',
        'data': [
            {'task': 'task1', 'status': 'success', 'duration': 100},
            {'task': 'task2', 'status': 'success', 'duration': 80},
            {'task': 'task4', 'status': 'failed', 'duration': 30}
        ]
    },
    {
        'filename': 'log_2024-01-17.json',
        'data': [
            {'task': 'task1', 'status': 'success', 'duration': 150},
            {'task': 'task3', 'status': 'success', 'duration': 180},
            {'task': 'task5', 'status': 'success', 'duration': 90}
        ]
    }
]

for log in sample_logs:
    file_path = logs_dir / log['filename']
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(log['data'], f, indent=2)
    print(f"Đã tạo file: {file_path}")

print()

print("=== Lấy toàn bộ file JSON bằng pathlib ===")
json_files = list(logs_dir.glob('*.json'))
print(f"Tìm thấy {len(json_files)} file JSON:")
for file in json_files:
    print(f"  - {file.name}")
print()

print("=== Phân tích ngày từ tên file và đọc JSON ===")
all_data = []

for file_path in json_files:
    filename = file_path.stem  
    date_str = filename.replace('log_', '')
    
    try:
        log_date = datetime.strptime(date_str, '%Y-%m-%d')
        
        with open(file_path, 'r', encoding='utf-8') as f:
            records = json.load(f)
        
        for record in records:
            record['date'] = log_date.date()
            record['filename'] = file_path.name
            all_data.append(record)
        
        print(f"File: {file_path.name} → Date: {log_date.date()} → Records: {len(records)}")
    
    except ValueError as e:
        print(f"Không thể parse ngày từ file: {file_path.name}")

print()

print("=== Tạo DataFrame từ dữ liệu ===")
df = pd.DataFrame(all_data)
print(df)
print()

print("=== Thông tin DataFrame ===")
df.info()
print()

print("=== Tổng hợp dữ liệu theo ngày ===")
daily_summary = df.groupby('date').agg({
    'duration': ['sum', 'mean', 'count'],
    'status': lambda x: (x == 'success').sum()
}).round(2)

daily_summary.columns = ['total_duration', 'avg_duration', 'total_tasks', 'success_tasks']
daily_summary = daily_summary.reset_index()

print(daily_summary)
print()

daily_summary['success_rate'] = (
    daily_summary['success_tasks'] / daily_summary['total_tasks'] * 100
).round(2)

print("=== Báo cáo chi tiết ===")
print(daily_summary)
print()

print("=== Xuất báo cáo ra CSV ===")
daily_summary.to_csv('daily_report.csv', index=False)
print("Đã xuất báo cáo ra file: daily_report.csv")
print()

print("=== Kiểm tra nội dung daily_report.csv ===")
report_check = pd.read_csv('daily_report.csv')
print(report_check)
print()

print("=== Thống kê theo task ===")
task_summary = df.groupby('task').agg({
    'duration': ['sum', 'mean', 'count'],
    'status': lambda x: (x == 'success').sum()
}).round(2)
task_summary.columns = ['total_duration', 'avg_duration', 'run_count', 'success_count']
task_summary = task_summary.reset_index()
print(task_summary)
