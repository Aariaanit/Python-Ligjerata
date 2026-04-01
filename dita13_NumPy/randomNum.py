from numpy import random
import numpy as np

x = random.randint(100)

print(x)

print()

x = random.choice([1, 3, 5, 7], p=[0.1, 0.3, 0.4, 0.2], size=(100))

print(x)


#####
arr = np.array([1, 2, 3, 4, 5])

print(random.permutation(arr))