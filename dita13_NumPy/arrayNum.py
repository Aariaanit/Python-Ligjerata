import numpy as np #pip install numpy

#Array Indexing
print()
print('Array Indexing')

x = np.array([1, 2, 3, 4])

print(x[1])
print(x[2] + x[3])

y = np.array([
                [1,2,3,4,5], 
                [6,7,8,9,10]
              ])

print('Elementi i dyte ne rreshtin e pare: ', y[0, 1])
print('Elementi i tret ne rreshtin e dyte: ', y[1,2])

z = np.array([
     [
        [1, 2, 3], 
        [4, 5, 6]
     ],
    [
        [7, 8, 9], 
        [10, 11, 12]]
    ])

print(z[0, 1, 2])

# NumPy Array Slicing

a = np.array([1, 2, 3, 4, 5, 6, 7])

print(a[0:5])   
print(a[2:])
print(a[:4])