#NumPy is a Python library.
#NumPy is used for working with arrays.
#NumPy is short for "Numerical Python".

#pip install numpy
import numpy as np

#Version Numpy
print(np.__version__)

arr = np.array([1,2,3,4])

print(arr)

#ndarray
print(type(arr))

#Dimensions in Arrays

arr = np.array(42)

print(arr)

arr = np.array([1, 2, 3, 4, 5])

print(arr)


arr = np.array(
    [
        [1, 2, 3], 
        [4, 5, 6]
    ])

print(arr)

arr = np.array(
    [
        [
            [1, 2, 3], 
            [4, 5, 6]
        ], 
        [
            [1, 2, 3], 
            [4, 5, 6]
        ]
    ]
)

print(arr)
