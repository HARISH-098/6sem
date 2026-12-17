import numpy as np
import pandas as pd
import statistics as st

# Student Data
name = ["ANKIT", "RAHUL", "PRIYA"]
age = [22, 25, 23]
marks = [85, 90, 95]

# 1. NumPy Array
arr = np.array(marks)

print("----- NUMPY OPERATIONS -----")

print("NumPy Array:", arr)

# Mean
print("Mean:", np.mean(arr))

# Median
print("Median:", np.median(arr))

# Maximum
print("Maximum:", np.max(arr))

# Minimum
print("Minimum:", np.min(arr))

# Sum
print("Sum:", np.sum(arr))

# Standard Deviation
print("Standard Deviation:", np.std(arr))

# Reshape
new_arr = arr.reshape(3, 1)
print("Reshaped Array:\n", new_arr)


# 2. Pandas DataFrame
print("\n----- PANDAS OPERATIONS -----")

data = pd.DataFrame({
    "Name": name,
    "Age": age,
    "Marks": marks
})

print(data)

print("\nData Description:")
print(data.describe())


# 3. Statistics Library
print("\n----- STATISTICS OPERATIONS -----")

print("Mean:", st.mean(marks))
print("Median:", st.median(marks))
print("Mode:", st.mode(marks))
print("Variance:", st.variance(marks))
print("Standard Deviation:", st.stdev(marks))