import numpy as np

# ==========================================
# Array Indexing
# ==========================================

print("--- 1D Array Indexing ---")
a = np.array([1, 2, 3, 4])
print(f"Array: {a}")
print(f"Element at index 0: {a[0]}")

print("\n--- 2D Array Indexing ---")
a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])
print(f"2D Array:\n{a}")
print(f"Element at [1, 2] (Row 1, Col 2): {a[1, 2]}") # 0-indexed, so row 1 is the second row

print("\n--- 3D Array Indexing ---")
a = np.array([[[1, 2, 3, 4],
               [5, 6, 7, 8],
               [9, 10, 11, 12]],
              [[13, 14, 15, 16],
               [17, 18, 19, 20],
               [21, 22, 23, 24]]])
# Corrected second block values for clarity to distinguish from first block
print(f"3D Array Shape: {a.shape}")
print(f"Element at [1, 1, 3] (Block 1, Row 1, Col 3): {a[1, 1, 3]}")
