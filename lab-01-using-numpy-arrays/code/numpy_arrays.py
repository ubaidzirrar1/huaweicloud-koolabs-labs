# Lab 1 - Using NumPy Arrays
# Recreated from the lab steps. This code ran in the ModelArts notebook.
# The notebook storage was mounted at /data/input (the OBS "input" folder).

import numpy as np

# ---------------------------------------------------------------
# Step 3 - Create arrays
# ---------------------------------------------------------------
arr1 = np.array([1, 2, 3, 4, 5])
print("arr1:", arr1)

arr2 = np.array([[1, 2, 3],
                 [4, 5, 6]])
print("arr2:\n", arr2)

# ---------------------------------------------------------------
# Step 4 - Indexing and slicing (take parts of an array)
# ---------------------------------------------------------------
print("First value:", arr1[0])        # 1
print("Last value:", arr1[-1])        # 5
print("Middle part:", arr1[1:4])      # [2 3 4]
print("One row:", arr2[1])            # [4 5 6]
print("One value:", arr2[0, 2])       # 3

# ---------------------------------------------------------------
# Step 5 - arange and linspace (make number ranges)
# ---------------------------------------------------------------
arr_range = np.arange(0, 10, 2)       # 0, 2, 4, 6, 8
print("arange:", arr_range)

arr_space = np.linspace(0, 1, 5)      # 5 numbers from 0 to 1
print("linspace:", arr_space)

# ---------------------------------------------------------------
# Step 6 - diag, all, any, where
# ---------------------------------------------------------------
arr_diag = np.diag([1, 2, 3])         # numbers on the diagonal
print("diag:\n", arr_diag)

print("all > 0:", np.all(arr1 > 0))         # True - every value is > 0
print("any > 4:", np.any(arr1 > 4))         # True - one value is > 4
print("where > 3:", np.where(arr1 > 3))     # positions of values > 3

# ---------------------------------------------------------------
# Step 7 - Save arrays as .npy files in the input folder
# ---------------------------------------------------------------
np.save("/data/input/task_02_arr1.npy", arr1)
np.save("/data/input/diag.npy", arr_diag)
np.save("/data/input/arr9.npy", arr_range)

print("Files saved in /data/input")
