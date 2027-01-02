"""
In Pandas, Fancy Indexing means selecting multiple specific rows or columns using a list of labels or positions.

In simple words: You can select multiple rows or columns at once instead of selecting them one by one.
"""
import pandas as pd
data = {
"Name": ["Ravi", "Amit", "Sita", "Rahul", "Ankit"],
"Salary": [50000, 60000, 45000, 70000, 40000],
"City": ["Patna", "Delhi", "Patna", "Mumbai", "Delhi"]
}
df = pd.DataFrame(data)
print(df)
# .1 Multiple Columns Select
print(df[["Name", "Salary"]])

# .2 Multiple Rows Select (by position)
print(df.iloc[[0, 2, 4]])

# .3 Rows + Columns Select
print(df.iloc[[0, 2], [0, 1]])

# .4 Label Based Selection
print(df.loc[[0, 3], ["Name", "City"]])