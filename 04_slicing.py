import numpy as np

# ==========================================
# Array Slicing
# ==========================================

print("--- 1D Array Slicing ---")
a = np.array([1, 2, 3, 4])
print(f"Array: {a}")
print(f"Slice [1:3]: {a[1:3]}")

print("\n--- 2D Array Slicing ---")
a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])
print(f"2D Array:\n{a}")
# Rows 1 to 3 (exclusive), Cols 2 to 4 (exclusive)
print(f"Slice [1:3, 2:4]:\n{a[1:3, 2:4]}")

print("\n--- 3D Array Slicing ---")
a = np.array([[[1, 2, 3, 4],
               [5, 6, 7, 8],
               [9, 10, 11, 12]],
              [[13, 14, 15, 16],
               [17, 18, 19, 20],
               [21, 22, 23, 24]]])
# Block 1, Rows 1:3, Cols 1:4
print(f"3D Slice [1, 1:3, 1:4]:\n{a[1, 1:3, 1:4]}")
