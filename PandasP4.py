# join and marges
import pandas as pd
data = {
    "Name":["Bob","David","Anna","Swester","burder","Charlie"],
    "Age":[30,'null',20,26,29,'null'],
    "Department":["IT","HR","IT","Finance","HR","IT"],
    "Salary":[22000,30000,'null',34000,'null',35000]
}
df1 = pd.DataFrame(data)
Department_info = {
    "Department": ["HR","IT","Finance"],
    "Location":["New York","San Francisco","Chicago"],
    "Manager":["Latur","Steve","Nina"]
}
df2 = pd.DataFrame(Department_info)
print(df2)
#for concat
print(pd.concat([df1, df2],axis = 1))
# for merge
print(pd.merge(df1,df2, on = "Department"))
