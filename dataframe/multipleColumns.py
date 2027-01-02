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
print(df["emp_id"])
print(df.emp_id)
print(df[["emp_id","name","city"]])
print(df.iloc[2])
df.index=['a','b','c','d','e','f','g','h','i','j','k']
print(df)
print(df.iloc[0:5,0:3])
print(df.loc[0:6,["salary","post"]])



