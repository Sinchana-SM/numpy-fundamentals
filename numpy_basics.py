
import numpy as np

# 1D Array
arr_1d = np.array([10, 20, 30, 40, 50])

# 2D Array
arr_2d = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

# 3D Array
arr_3d = np.array([
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
])

print("1D Array:", arr_1d)
print("1D Shape:", arr_1d.shape)

print("\n2D Array:", arr_2d)
print("2D Shape:", arr_2d.shape)

print("\n3D Array:", arr_3d)
print("3D Shape:", arr_3d.shape)

# Broadcasting
a = np.array([10, 20, 30])
b = 5

print("\nBroadcasting:", a + b)

# Vectorised Operations
x = np.array([1, 2, 3, 4, 5])

print("Addition:", x + 10)
print("Multiplication:", x * 2)
print("Square:", x ** 2)

# Matrix Multiplication
A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

result = np.matmul(A, B)

print("\nMatrix Multiplication:")
print(result)
# Additional NumPy Operations

numbers = np.array([10, 20, 30, 40, 50])

print("\nMinimum:", np.min(numbers))
print("Maximum:", np.max(numbers))
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))