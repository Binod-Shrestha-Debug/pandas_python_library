
"""
What is a DataFrame in Pandas?

A DataFrame is a two-dimensional data structure in Pandas
that stores data in rows and columns, just like an Excel
spreadsheet or a database table.

In simple words, a DataFrame helps us organize, store,
analyse, and manipulate data in a table format.

What is a Data Structure?

A Data Structure is a way of organizing, storing, and
managing data in a computer so that we can access,
update, and use it efficiently.

In simple words: Data Structure means arranging data
in an organized way so that we can easily work with it.
"""

# Import libraries
import pandas as pd
import numpy as np


# 1. DataFrame using dictionary method
df_dict = pd.DataFrame({
    "emp_id": [101, 102, 103, 104, 105, 106],
    "emp_name": ["Binod", "Manish", "Bijaya", "Saroj", "Ram", "Sita"],
    "emp_salary": [10000, 20000, 30000, 40000, 50000, 60000],
    "department": ["IT", "HR", "Finance", "Management", "Marketing", "Sales"]
})

print("DataFrame using dictionary:\n", df_dict)
# 2. DataFrame using nested lists
df_nested_lists = [
    [1, "Binod", "HR", 20000],
    [2, "Manish", "IT", 40000],
    [3, "Bijaya", "Management", 60000],
    [4, "Saroj", "Business", 90000],
    [5, "Ram", "Finance", 35000],
    [6, "Sita", "Marketing", 45000]
]
col_name = ["emp_id", "emp_name", "department", "salary"]
df_created_list = pd.DataFrame(df_nested_lists, columns=col_name)
print("DataFrame using nested lists:\n", df_created_list)

# 3. DataFrame created using NumPy
df_numpy = np.array([
    [1, "Binod", "HR", 20000, "2002-05-12", "Male", 24, "binod@gmail.com", "Kathmandu", 2],
    [2, "Manish", "IT", 40000, "2001-08-20", "Male", 25, "manish@gmail.com", "Pokhara", 3],
    [3, "Bijaya", "Management", 60000, "2000-03-15", "Male", 26, "bijaya@gmail.com", "Lalitpur", 4],
    [4, "Saroj", "Business", 90000, "1999-11-10", "Male", 27, "saroj@gmail.com", "Chitwan", 5],
    [5, "Sita", "Finance", 35000, "2002-07-25", "Female", 24, "sita@gmail.com", "Kathmandu", 2],
    [6, "Gita", "Marketing", 45000, "2001-01-18", "Female", 25, "gita@gmail.com", "Bhaktapur", 3],
    [7, "Ram", "IT", 55000, "1998-09-05", "Male", 28, "ram@gmail.com", "Butwal", 6],
    [8, "Hari", "Sales", 30000, "2003-12-22", "Male", 23, "hari@gmail.com", "Dharan", 1],
    [9, "Anita", "HR", 50000, "2000-06-14", "Female", 26, "anita@gmail.com", "Pokhara", 4],
    [10, "Ramesh", "Finance", 70000, "1997-04-30", "Male", 29, "ramesh@gmail.com", "Kathmandu", 7]
])
col_numpy = [
    "emp_id",
    "emp_name",
    "Department",
    "Salary",
    "DOB",
    "Gender",
    "Age",
    "Email",
    "City",
    "Experience"
]

df_numpy_created = pd.DataFrame(df_numpy, columns=col_numpy)
print("DataFrame created using NumPy:\n", df_numpy_created)


# 4. Basic DataFrame information
print("\nFirst 5 records:\n", df_numpy_created.head())
print("\nLast 5 records:\n", df_numpy_created.tail())
print("\nShape:\n", df_numpy_created.shape)
print("\nSize:\n", df_numpy_created.size)
print("\nDimensions:\n", df_numpy_created.ndim)
print("\nColumn names:\n", df_numpy_created.columns)
print("\nData types:\n", df_numpy_created.dtypes)
print("\nStatistical information:\n", df_numpy_created.describe())
