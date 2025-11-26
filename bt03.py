import numpy as np

arr = np.arange(12).reshape(3, 4)
print("Mảng ban đầu:")
print(arr)
print()

row_2 = arr[1]
print("Hàng 2:", row_2)

col_3 = arr[:, 2]
print("Cột 3:", col_3)

submatrix = arr[1:3, 1:3]
print("Submatrix:", submatrix)
print()

arr_float = arr.astype(np.float64)
print("Mảng sau khi chuyển dtype:")
print(arr_float)
print("Dtype mới:", arr_float.dtype)
