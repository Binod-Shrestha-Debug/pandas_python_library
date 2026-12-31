import pandas as pd

"""
# 1. Data Types of Series (dtype)
# dtype tells us what type of data is stored inside a Series.

a = pd.Series([10, 20, 30])                 # int64
b = pd.Series([10.5, 20.5, 30.5])           # float64
c = pd.Series(["Ram", "Hari", "Shyam"])      # object
d = pd.Series([True, False, True])           # bool
e = pd.Series([10, "Ram", 20.5])             # object

# 2. Missing Values
# Missing values mean data is not available.

f = pd.Series([10, 20, None])                # float64
g = pd.Series(["Ram", "Hari", None])         # object
h = pd.Series([True, False, None])           # object

# 3. How to Check Data Type of Series
print(a.dtype)

# 4. How to Change Data Type of Series
# astype() converts one data type into another.

s = pd.Series([10, 20, 30])
s = s.astype(float)

print(s)
print(s.dtype)

# 5. Accessing Data from Series

# A. Position Indexing (iloc[])
# Accessing data using numerical positions (0, 1, 2, 3...)

marks = pd.Series([10, 20, 30, 40])

print(marks.iloc[0])  # 10
print(marks.iloc[2])  # 30

# B. Label Indexing (loc[])
# Accessing data using index labels (A, B, C, D...)

marks_single_line = pd.Series(
    [1, 2, 3, 4],
    index=["A", "B", "C", "D"]
)

print(marks_single_line.loc["A"])  # 1
print(marks_single_line.loc["C"])  # 3

# 6. Difference Between loc[] and iloc[]
# loc[]  = Access data using labels.
# iloc[] = Access data using integer positions.

# IMPORTANT:
# dtype  = Checks data type.
# astype() = Changes data type.
# iloc[] = Position indexing.
# loc[]  = Label indexing.
"""
series=pd.Series([1,2,3,4,55.55])
print(series)

c = pd.Series(["Ram", "Hari", "Shyam"])
print(c)
print(c.dtype)

converting=pd.Series([1,2,3,4,5,0])
converted=converting.astype(bool)
print(converted)


