import numpy as np

# ==========================================
# Array Creation Methods
# ==========================================

print("--- 1. numpy.array (from list) ---")
list1 = [1, 2, 3, 4]
a = np.array(list1)
print(f"Array from list: {a}")

print("\n--- 2. numpy.zeros ---")
# Creates an array of zeros
a = np.zeros(5)
print(f"Zeros: {a}")

print("\n--- 3. numpy.ones ---")
# Creates an array of ones
a = np.ones(5)
print(f"Ones: {a}")

print("\n--- 4. numpy.arange ---")
# Evenly spaced values (like range)
a = np.arange(10)
print(f"Range(10): {a}")

a = np.arange(0, 10, 2)
print(f"Range(0, 10, 2): {a}")

print("\n--- 5. numpy.linspace ---")
# Evenly spaced values between start and stop (inclusive)
# default creates 50 samples
a = np.linspace(0, 10, 5) 
print(f"Linspace (5 elements): {a}")

print("\n--- 6. numpy.eye ---")
# Identity matrix (ones on diagonal)
a = np.eye(3)
print(f"Identity 3x3:\n{a}")

a = np.eye(3, 4, k=-1) # k shifts the diagonal
print(f"Eye with shift k=-1:\n{a}")

print("\n--- 7. numpy.full ---")
# Filled with a constant value
a = np.full((3, 4), 5) # Shape (3,4), fill value 5
print(f"Full (3x4) with 5:\n{a}")

print("\n--- 8. numpy.random.randint ---")
# Random integers
a = np.random.randint(0, 10, 10) # 10 values between 0 and 10
print(f"Random Ints (1D): {a}")

a = np.random.randint(0, 10, (3, 4)) # 3x4 array
print(f"Random Ints (3x4):\n{a}")

print("\n--- 9. numpy.random.random ---")
# Random floats [0.0, 1.0)
a = np.random.random((3, 4))
print(f"Random Floats (3x4):\n{a}")
