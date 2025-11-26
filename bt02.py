import json

print("=== Ghi file data.txt ===")
with open('data.txt', 'w', encoding='utf-8') as file:
    file.write("Dòng 1: Học Python rất thú vị\n")
    file.write("Dòng 2: Làm việc với file rất quan trọng\n")
    file.write("Dòng 3: JSON là định dạng dữ liệu phổ biến\n")
    file.write("Dòng 4: Context manager giúp code an toàn hơn\n")
    file.write("Dòng 5: Lập trình là nghệ thuật giải quyết vấn đề\n")
print("Đã ghi 5 dòng vào file data.txt")
print()

print("=== Đọc file data.txt ===")
with open('data.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(line.strip())
print()

student = {
    "name": "An",
    "age": 20,
    "scores": [8, 9, 7]
}
print("=== Dict sinh viên ===")
print(student)
print()

print("=== Ghi file student.json ===")
with open('student.json', 'w', encoding='utf-8') as file:
    json.dump(student, file, ensure_ascii=False, indent=2)
print("Đã ghi thông tin sinh viên vào student.json")
print()

print("=== Đọc file student.json ===")
with open('student.json', 'r', encoding='utf-8') as file:
    student_data = json.load(file)
print("JSON đọc từ file:", student_data)
