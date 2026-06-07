#DataFrame
import numpy as np
import pandas as pd
data = {
    "Name":["Bob","David","Anna","Swester","burder","Charlie"],
    "Age":[30,np.nan,20,26,29,np.nan],
    "Department":["IT","HR","IT","Finance","HR","IT"],
    "Salary":[22000,30000,np.nan,34000,np.nan,35000]
}
df = pd.DataFrame(data)
print(df)
print(df.head(2))
print(df.tail(3))
#use of loc and iloc
print(df.iloc[1:3])

print(df.loc[1:3,["Name","Salary"]])
       
#to drop any row or colume
print(df.drop("Age",axis = 1))

#to calculate rows and colume used
print(df.shape)

#to calculate statastical values (only for float type data)
print(df.describe())

#Broadcasting
df["Salary"] = df["Salary"] + 5000
print(df["Salary"])

#rename the colume
df.rename(columns = {"Department":"Dept"},inplace = True) # inplce is for to modify the orginal data
print(df)

print(df["Dept"].unique())     # How many departments are there 
print(df["Dept"].value_counts())   #Employee works in selected dept count

#incernt a new colume
df["promoted Salary"] = df["Salary"] * 10
print(df)

#to find the null values in our data set
print(df.isnull().sum())

print(df.dropna())   #to drop the null values row

#to fill the (null)missing value
print(df["Age"].fillna(df["Age"].mean()))

print(df["Salary"].fillna(df["Salary"].median()))

#for forword fill and backword fill
print(df["Age"].ffill())
print(df["Age"].bfill())

#to replce the name
df["Name"] = df["Name"].replace("charlie","Rose")
print(df)


#Duplicates
df_dup = df[df.duplicated(keep = "first")]
print(df_dup)
df = df.drop_duplicates()
print(df)

#invalid values
#Lambda -> python

df["promoted Salary"] = df["promoted Salary"].apply(lambda x: x/10 if x > 650000 else x)
print(df)
# name = "Alice_frrnandes"
#df[["first_name ","last_name"]] = df["name"].str.split("_")

# to apply and lambda
def multiplying_age(x):
    return x*2
df["Age"] = df["Age"].apply(multiplying_age)
print(df["Age"])

df["Age"] = df["Age"].apply(lambda x : x/2)
print(df["Age"])
