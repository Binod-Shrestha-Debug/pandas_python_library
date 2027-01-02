import pandas as pd
data = {
"Name": ["Ravi", "Amit", "Sita", "Rahul", "Ankit", "Riya", "Sumit"],
"City": ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Kolkata"],
"Email": ["ravi@gmail.com", "amit@yahoo.com", "sita@gmail.com",
"rahul@outlook.com", "ankit@gmail.com", "riya@yahoo.com", "sumit@gmail.com"]
}
df=pd.DataFrame(data)
print(data)
print(df[df["Name"].str.startswith("A")])
print(df[df["Name"].str.endswith("t")])
print(df[df["Name"].str.contains("i")])
print(df[df["Email"].str.endswith("@gmail.com")])
print(df[df["Name"].str.lower().str.startswith("r")])
print(df[df["Email"].str.upper().str.startswith("A")])


# 1.Filter records where the Name is exactly "Ravi"
print(df[df["Name"]=="Ravi"])

# 2.Retrieve rows where the City is "Patna".
print(df[df["City"]=="Patna"])

# 3..Select all records where the Name contains the substring "a".
print(df[df["Name"].str.contains("a")])

# 4..Extract rows where the Name starts with the letter "R".
print(df[df["Name"].str.startswith("R")])

# 5..Identify records where the Name ends with the letter "t".
print(df[df["Name"].str.endswith("t")])


# 6..Filter records where the Email domain is "gmail.com".
print(df[df["Email"].str.endswith("gmail.com")])

# 7..Retrieve rows where the Name contains "i" and City is "Patna".
print(df[(df["Name"].str.contains("i")) & (df["City"] == "Patna")])

# 8..Select records where the Name contains "a" OR City is "Delhi".
print(df[(df["Name"].str.contains("a")) | (df["City"] == "Delhi")])

# 9.Extract records where the Email ends with "yahoo.com".
print(df[df["Email"].str.endswith("yahoo.com")])

# 10.Perform a case-insensitive search to find Names containing "ra".
print(df[df["Name"].str.lower().str.contains("ra")])

# 11.Filter records where the Name does NOT contain the substring "a".
print(df[~(df["Name"].str.contains("a"))])

# 12.Retrieve rows where the length of Name is exactly 5 characters.
print(df[df["Name"].str.len()==5])

# 13.Extract records where the Email username (before '@') contains the letter "r".
print(df[df["Email"].str.split("@").str[0].str.contains("r")])

# 14.Filter rows where the City starts with the letter "P".
print(df[df["City"].str.startswith("P")])

# 15.Identify records where the Name contains only vowels (a, e, i, o, u) using regex.
print(df[df["Name"].str.fullmatch(r"[aeiouAEIOU]+")])