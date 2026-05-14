#pip install pandas

import pandas as pd

mydataset = {
  'Programing Language': ["PHP", "SQL", "Python"],
  'years': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)

print(myvar)


print(pd.__version__)

#Panda Series

a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)


a = [1, 7, 2]

myvar = pd.Series(a, index = ["x", "y", "z"])

print(myvar)

calories = {"day1": 420, "day2": 380, "day3": 390}

myvar = pd.Series(calories, index = ["day1", "day2", "day3"])

print(myvar)