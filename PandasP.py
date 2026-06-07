import pandas as pd
s = pd.Series([10,20,30,40,50])
print(s)
print(s.dtype)
print(s.values)
print(s.index)
s.name = "Calories"
print(s.name)
print(s)
# indexing
print(s[0])
print(s[:2])
print(s[3:])
print(s[-2:-4:-1])
#iloc -> location based indexing
print(s.iloc[3])
print(s.iloc[[2,3,4]])
#change the integer into strings
index = ["apple", "banana", "grapes", "orange", "papaya"]
s.index = index
print(s)
print(s['banana'])
#loc -> location based indexing
print(s.loc['grapes'])
#indexing in string for starting and ending both are included
print(s['banana':'papaya'])
