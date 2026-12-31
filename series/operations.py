# arithmetic operations
import pandas as pd
series_arithmetic=pd.Series([10,20,30,50,40,70,80,70])
print("+",series_arithmetic+100)
print("-",series_arithmetic-100)
print("*",series_arithmetic*100)
print("/",series_arithmetic/100)
print("**", series_arithmetic ** 11)
print("%", series_arithmetic % 3)
print("series_arithmetic discount",series_arithmetic+series_arithmetic*20)

# series vs series operation
combined_one=pd.Series([1,2,3,4])
combined_two=pd.Series([5,6,7,8])
print("add\n",combined_one+combined_two)

# NaN combined
combined_one=pd.Series([1,2,3,4,5]) #it gives none value
combined_two=pd.Series([5,6,7,8])
print("add\n",combined_one+combined_two)

# nan with label index
combined_one=pd.Series([1,2,3,4],['a','b','c','d'])
combined_two=pd.Series([5,6,7,8],['a','b','c','d'])
print("add\n",combined_one+combined_two)

# combined with NaN
combined_one=pd.Series([1,2,3,4],['a','b','c','e'])
combined_two=pd.Series([5,6,7,8],['a','b','c','d'])
print("add\n",combined_one+combined_two)

# increase all values greater than 30 by 5%
increase_values = pd.Series([10, 20, 30, 40, 50], ['a', 'b', 'c', 'd', 'e'])
increase_by10 = increase_values[increase_values > 30] + increase_values[increase_values > 30] * 5 / 100
print("increase value:\n", increase_by10)

# decrease values less than 40 by 5
decrease_values = pd.Series([10, 20, 30, 40, 50], ['a', 'b', 'c', 'd', 'e'])
decrease_by5=decrease_values[decrease_values < 40] - 5
print("decrease by 5",decrease_by5)

# convert negative values to positive using condition
negative_values = pd.Series([10, -20, 30, -40, 50, -60])
negative_to_positive = negative_values[negative_values < 0] * -1
print("Negative to positive:\n", negative_to_positive)

values = pd.Series([10, 20, 30, 40, 50, 60, -10, -30, 100])

# Q3: Multiply values greater than or equal to 50 by 2
q3 = values[values >= 50] * 2
print("Q3: Multiply values >= 50 by 2\n", q3)


# Q4: Add 100 to values less than or equal to 20
q4 = values[values <= 20] + 100
print("\nQ4: Add 100 to values <= 20\n", q4)

#  Divide values less than 30 by 2
q6 = values[values < 30] / 2
print("\nQ6: Divide values < 30 by 2\n", q6)


#  Add 10% bonus only to values between 30 and 50
q7 = values[(values >= 30) & (values <= 50)] + values[(values >= 30) & (values <= 50)] * 10 / 100
print("\nQ7: Add 10% bonus to values between 30 and 50\n", q7)


# Multiply values divisible by 20 by 3
q9 = values[values % 20 == 0] * 3
print("\nQ9: Multiply values divisible by 20 by 3\n", q9)


# 1: Increase values greater than 25 by 5 and keep others unchanged
# 2: Replace values greater than 40 with their square

