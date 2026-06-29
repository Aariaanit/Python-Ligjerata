#pip install pandas

import pandas as pd


print(pd.__version__)

mydataset = {
  'Programing Language': ["PHP", "SQL", "Python"],
  'years': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)

#Panda Series
a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)


a = [1, 7, 2, 5]

myvar = pd.Series(a, index = ["x", "y", "z", "w"])

print(myvar)

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories, index = ["day1", "day2", "day3"])

print(myvar)