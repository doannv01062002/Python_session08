import numpy as np

a = np.array([[1], [2], [3], [4]])
print("=== Mảng a (4,1) ===")
print(a)
print(f"Shape của a: {a.shape}")
print()

b = np.array([[10, 20, 30, 40, 50]])
print("=== Mảng b (1,5) ===")
print(b)
print(f"Shape của b: {b.shape}")
print()

result = a * b
print("=== Kết quả a * b (Broadcasting) ===")
print(result)
print(f"Shape của kết quả: {result.shape}")
print()

sqrt_result = np.sqrt(result)
print("=== Áp dụng sqrt() ===")
print(sqrt_result)
print()

log_result = np.log(result)
print("=== Áp dụng log() (logarit tự nhiên) ===")
print(log_result)
print()

print("=== Thống kê theo axis=1 (theo từng hàng) ===")
min_axis1 = np.min(result, axis=1)
max_axis1 = np.max(result, axis=1)
mean_axis1 = np.mean(result, axis=1)
std_axis1 = np.std(result, axis=1)

print(f"Min theo axis=1:  {min_axis1}")
print(f"Max theo axis=1:  {max_axis1}")
print(f"Mean theo axis=1: {mean_axis1}")
print(f"Std theo axis=1:  {std_axis1}")
print()

print("=== Thống kê theo axis=0 (theo từng cột) ===")
min_axis0 = np.min(result, axis=0)
max_axis0 = np.max(result, axis=0)
mean_axis0 = np.mean(result, axis=0)
std_axis0 = np.std(result, axis=0)

print(f"Min theo axis=0:  {min_axis0}")
print(f"Max theo axis=0:  {max_axis0}")
print(f"Mean theo axis=0: {mean_axis0}")
print(f"Std theo axis=0:  {std_axis0}")
