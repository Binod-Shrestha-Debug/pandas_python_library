import pandas as pd
data = {
"Name": ["Ravi", "Amit", "Sita", "Rahul", "Ankit", "Riya", "Sumit", "Neha", "Karan", "Pooja"],
"Age": [25, 30, 28, 35, 27, 24, 32, 29, 31, 26],
"City": ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Kolkata", "Mumbai", "Delhi",
"Patna"],
"Department": ["IT", "HR", "Finance", "IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
"Salary": [50000, 60000, 45000, 70000, 40000, 55000, 48000, 52000, 65000, 43000],
"Email": [
"ravi@gmail.com", "amit@yahoo.com", "sita@gmail.com",
"rahul@outlook.com", "ankit@gmail.com", "riya@yahoo.com",
"sumit@gmail.com", "neha@gmail.com", "karan@yahoo.com", "pooja@gmail.com"
]
}
df=pd.DataFrame(data)
print(df)
# 1.Retrieve records where Salary > 50,000
print(df.query("Salary>50000"))

# 2.Filter rows where City is "Patna"
print(df.query("City=='Patna' "))

#3..Select records where Age < 30
print(df.query("Age<30"))

# 4.Retrieve rows where Department is "IT"
print(df.query("Department=='IT'"))

# 5.Retrieve records where Salary > 50,000 AND City is "Patna"
print(df.query("Salary>50000 and City=='Patna' "))

# 7.Select records where City is "Delhi" OR "Mumbai"
print(df.query("City=='Delhi' or City=='Mumbai'"))

# 8..Filter rows where Age is between 25 and 35
print(df.query("Age>=25 and Age<=35"))

# 8..Retrieve records where Department is not "HR"
print(df.query("Department != 'HR'"))

# 9..Filter rows where Salary is in [40000, 50000, 60000.]
print(df.query("Salary in [40000,50000,60000]"))


# 9.Retrieve employees who are from Patna and working in IT department\
print(df.query("City=='Patna' and Department=='IT' "))

# 10.Filter employees whose Salary is high (>60,000) but Age < 30
print(df.query("Salary>60000 and Age<30"))

# 11. Select employees whose Name does NOT contain "i" AND City is not "Delhi"
print(df.query("~ Name.str.contains('i') and City!='Delhi'"))

# 12.Retrieve employees whose Email domain is gmail AND Department is HR.
print(df.query("Email.str.endswith('gmail.com') and Department=='HR' "))

# 13.Filter records where Salary is highest in the dataset
print(df[df["Salary"] == df["Salary"].max()])