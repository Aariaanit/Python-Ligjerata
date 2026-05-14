import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix

arr = np.array([
  [0, 1, 2],
  [1, 0, 0],
  [2, 0, 0]
])

newarr = csr_matrix(arr)

print(connected_components(newarr))

#Euclidean Distance
from scipy.spatial.distance import euclidean

p1 = (1, 2)
p2 = (10, 2)

res = euclidean(p1, p2)

print(res)