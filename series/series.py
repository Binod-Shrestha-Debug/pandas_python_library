import pandas as pd
"""
What is Series in Pandas?
A Series in Pandas is a one-dimensional data structure that stores a collection of values along with their labels (index).

In simple words:
A Series is like a single column in an Excel sheet, where each value has its own index (position or label).
"""
marks=pd.Series([100,200,300,400])
marks.index=["a","b","c","d"]
print(marks)

# alternative method
"""
Label indexing means accessing data using its name or label instead of its numerical position (index number).
"""
marks_single_line = pd.Series([1, 2, 3, 4], index=['A', 'B', 'C', 'D'])
print("marks with labeling index:", marks_single_line)
print(marks_single_line.iloc[2])

print(marks_single_line.iloc[2:4])
print("slicing",marks_single_line.iloc[[0,3]])
print(marks_single_line.loc["A"])
# alternate method
print("slicing with labeling index",marks_single_line.loc[["A","C"]])
print(marks_single_line.loc["A":"D"])
print(marks_single_line.dtype)


student_names=pd.Series(["Saroj","Bijaya","Manish","Binod"],index=[101,102,103,104])
print(student_names)
print("index of 101 is",student_names[101])

## converting dictionaries(dataframe) into series
dictionaries = {
    "name": "Binod Shrestha",
    "Age": 25,
    "Dob": "2001-11-30"
}

conversing = pd.Series(dictionaries)
print(conversing)
print("label name is :",dictionaries["name"])


