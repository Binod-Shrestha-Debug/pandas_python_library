import pandas as pd
emp_data={
    "emp_id":[101,102,103,104,105,106,107,108,109,110,111],
    "name":["Binod","Saroj","Manish","Bijaya","Nisana","Rita","Punita","Rita","Tirtha","Riyana","Avyaan"],
    "city":["Ktm","Gaighat","Japan","Khotang","Rolpa","Dang","Nepaltar","Bagmati","Lalitpur","Bhaktapur","Banepa"],
    "department":["IT","HR","Finance","Marketing","IT","HR","Sales","Finance","IT","Marketing","Sales"],
    "post":["Data Analyst","HR Manager","Accountant","Marketing Executive","Python Developer","HR Assistant","Sales Manager","Financial Analyst","Business Analyst","Digital Marketer","Sales Executive"],
    "salary":[50000,65000,45000,40000,60000,35000,70000,55000,75000,48000,42000]
}
df=pd.DataFrame(emp_data)
print(df)
x=df["salary"]>50000
print(x)
print(df["salary"]>50000)
# show all employees with salary greater than 50000
print(df[df["salary"]>50000])

# display employees from IT department
print(df[df["department"]=="IT"])

# get employees whose city is ktm.
print(df[df["city"] == "Ktm"])

# show employees  with salary less than 48,000
print(df[df["salary"]<48000])

# display employees whose name is "Binod"
print(df[df["name"]=="Binod"])

# show employees with salary between 45,000 and 55,000.
print(df[(df["salary"] >= 45000) & (df["salary"] <= 55000)])
# or another way
print(df[df["salary"].between(45000,55000)])

# get employees from Hr and salary >50000.
print(df[(df["department"]=="HR") & (df["salary"]>50000)])

# display employees from IT or Finance department.
print(df[(df["department"]=="IT") | (df["department"]=="Finance")])
# or another way
print(df[df["department"].isin(["IT","Finance"])])

# Display employees whose salary is in [45000,47000,60000]
print(df[df["salary"].isin([45000,47000,60000])])

