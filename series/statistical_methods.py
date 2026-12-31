import pandas as pd
info = pd.Series(
    [10, 20, 30, 40, 50, 60, 70, 80, 90, None],
    index=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
)
# 1.Statistical Functions
# print("\nSum:", info.sum())
# print("Minimum value:", info.min())
# print("Maximum value:", info.max())
# print("Mean / Average:", info.mean())
# print("Median:", info.median())
# print("Mode:", info.mode())
# print("Product:", info.prod())
# print("Count:", info.count())
# print("Standard Deviation:", info.std())
# print("Variance:", info.var())

#  Describe() Function

"""
describe() provides a complete statistical summary
of numerical data in one command.
"""
print("\nDescribe all statistical information:\n", info.describe())

#  Understanding Describe() 
# Output
# count = Number of non-missing values
# mean  = Average of all values
# std   = Standard deviation (data spread)
# min   = Smallest value
# 25%   = First quartile (Q1)
# 50%   = Second quartile (Median / Q2)
# 75%   = Third quartile (Q3)
# max   = Largest value

counts_values_info = pd.Series(
    [100, 10, 20, 90, 30, 30, 40, None],
    index=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
)

print("Original Series:\n", counts_values_info)

# 2. value_counts()
# Counts how many times each unique value appears.
# By default, it ignores missing values (None/NaN).
print("\nCount of each value:\n", counts_values_info.value_counts())
# 3. unique()
# Returns all unique values.
# Includes missing values (NaN).
print("\nUnique values:\n", counts_values_info.unique())

# 4. nunique()
# Counts the total number of unique values.
# By default, it ignores missing values.
print("\nNumber of unique values:\n", counts_values_info.nunique())

# 5. sort_values()

# Sorts Series according to values in ascending order by default.
# The original index labels remain attached to their values.
print("\nSorting by values (ascending):\n", counts_values_info.sort_values())

# Sorting values in descending order
print("\nSorting by values (descending):\n",counts_values_info.sort_values(ascending=False))


# 6. sort_index()
# Sorts Series according to index labels in ascending order.
print("\nSorting by index:\n", counts_values_info.sort_index())

# Sorting index labels in descending order
print("\nSorting index in descending order:\n",counts_values_info.sort_index(ascending=False))

# 7. Important Notes
# value_counts() = Counts the frequency of each unique value.
# unique()       = Returns unique values.
# nunique()      = Counts unique values.
# sort_values()  = Sorts according to values.
# sort_index()   = Sorts according to index labels.

