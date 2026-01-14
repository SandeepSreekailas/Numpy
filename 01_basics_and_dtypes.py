import numpy as np

# ==========================================
# Basics and Data Types (dtypes)
# ==========================================

print("--- Basics and Reshape ---")
# Basic 2D Array
a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])

# Reshaping to 1D
b = a.reshape(-1)
print(f"Original shape: {a.shape}")
print(f"Reshaped shape: {b.shape}")
print("-" * 20)

print("--- Data Types (dtype) ---")
# Checking dtype of an integer array
a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])
print(f"Integer array dtype: {a.dtype}")

# Checking dtype of a mixed/string array (inference)
d = np.array(['a', 'b', 'c'])
print(f"String array dtype: {d.dtype}")

# Specifying dtype explicitly
c = np.array([1, 2, 3, 4], dtype=np.float64)
print(f"Explicit float64 array: {c}")
print(f"Dtype: {c.dtype}")

e = np.array([1.1, 2.2, 3.3, 4.4], dtype=np.int32)
print(f"Explicit int32 array (truncated): {e}")
print(f"Dtype: {e.dtype}")
print("-" * 20)

print("--- Type Conversion (astype) ---")
# Converting types using astype
f = np.array([1, 2, 3, 4], dtype=np.int32)
g = f.astype(np.float64)
print(f"Converted to float64: {g}")
print(f"New dtype: {g.dtype}")

f = np.array([1, 2, 3, 4], dtype=np.int32)
g = f.astype(np.uint16)
print(f"Converted to uint16: {g}")
print(f"New dtype: {g.dtype}")
