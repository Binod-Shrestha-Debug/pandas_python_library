import pandas as pd

# # 1. Creating a Pandas Series

info = pd.Series(
    [10, 20, 30, 40, 50, 60, 70, 80, 90, None],
    index=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
)
# print("Original Series:\n", info)
# # 2. Accessing Top and Bottom Elements
# print("\nTop 5 elements:\n", info.head())
# print("\nTop 7 elements:\n", info.head(7))
# print("\nBottom 5 elements:\n", info.tail())
# print("\nBottom 8 elements:\n", info.tail(8))

# # 3. Series Properties
# print("\nNumber of dimensions:", info.ndim)
# print("Shape of Series:", info.shape)
# print("Total number of elements:", info.size)
# print("Index labels:", info.index)
# print("Actual values:", info.values)

# # 4. Naming the Index
# info.index.name = "Student info"
# print("\nSeries with index name:\n", info)

