import pandas as pd
fruit_protein = {
    "Avacado":2.0,
    "guava":1.4,
    "orange":1.9,
    "apple":0.7,
    "grapes":1.8,
    "mango":0.9,
    "kiwi":1.4,
    "banana":2.4,
}
s2 = pd.Series(fruit_protein,name = "protein")
s2.index.name = "protein"
print(s2)

#conditional selection
print(s2[s2>1])

#Logical orperations (And Or Not)
print(s2[(s2 >= 0.5) & (s2 <= 2.0)])

print(s2[(s2 >= 0.5) | (s2 <= 2.0)])

print(s2[~(s2>1)])

#modyfying the series
s2["mango"] = 2.8
print(s2)
