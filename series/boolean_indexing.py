import pandas as pd
boolean=pd.Series([10,25,30,15,50])
## 1.print value greater than 20 number.
print(boolean[boolean>20])
print(boolean[[True,False,True,False,True]])

# 
boolean1 = pd.Series([10, 25, 30, 45, 60, 75, 90, -5, 100])

# Print values between 30 and 100 (inclusive)
print(boolean1[(boolean1 >= 30) & (boolean1 <= 100)])

# # print all even numbers
print("even number",boolean1[(boolean1%2==0)])

# # print all odd number
print("odd number",boolean1[((boolean1%2!=0))])

# # print all negative values.
boolean2 = pd.Series([10, 25, 30, 45, -60, 75, 90, -5, 100])
print("negative number\n", boolean2[boolean2 < 0])

# print all positive numbers.
print("positive number\n",boolean2[(boolean2>0)])


# filter values present in [10,30,100]
# .isin() → filter using multiple specific values.
print("filter values present in:\n",boolean2[boolean2.isin([10,30,100])])

# print values not equal to 100
print("not equal\n",boolean2[(boolean2!=100)])

# print values less than 20 or greater than 80.
print("check conditions\n",boolean2[(boolean2<20)|(boolean2>80)])

# print values divisible by 6
print("divisible by 6\n",boolean2[(boolean2%6==0)])

# from marks,print:
# a.pass students(>=40)
# b.fail students(<40)

marks = pd.Series([35, 45, 60, 25, 80, 30, 90, 50, 20, 75])

# a. Pass students (marks >= 40)
print("Pass students:\n", marks[marks >= 40])

# b. Fail students (marks < 40)
print("Fail students:\n", marks[marks < 40])