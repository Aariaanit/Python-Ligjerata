import numpy as np
from scipy.sparse import csr_matrix

arr = np.array([7, 0, 0, 0, 0, 1, 1, 0, 2], dtype=int)

print(csr_matrix(arr))