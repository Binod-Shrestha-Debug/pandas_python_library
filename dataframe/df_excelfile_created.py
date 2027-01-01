import pandas as pd
# # read excel file
df=pd.read_excel("excelfilestudent.xlsx")
print(df)

# # read excel file only necessary column how to do it
df1=pd.read_excel("excelfilestudent.xlsx",usecols=["Roll.no","Rank"])
print(df1)

# read excel with multiple sheet name
df_sheet_multiple=pd.read_excel("project.xlsx",sheet_name="Sales_Data")
print(df_sheet_multiple)

# read excel with multiple sheet name access
df_sheet_multiple_access=pd.read_excel("project.xlsx",sheet_name=None)
print(df_sheet_multiple_access)
print(df_sheet_multiple_access["Sales_Data"])
for sheet_name,data in df_sheet_multiple_access.items():
    print("Sales_Data",sheet_name)
    print("data",data)

