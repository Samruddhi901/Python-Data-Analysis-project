#creating array
import numpy as np
a = np.array([1,2,3])
print(a)
#array operations
print(a + 2)
print(a * 2)

#shape and dimention
print(a.shape)

#indexing
print(a[0])
print(a[1:])
print(a[:1])

#2d array
arr = np.array([[1,2],[3,4]])
print(arr)
#reshape
print(arr.reshape(4,1))

#mathematical functions
print(np.mean(arr))

print(np.sum(arr))

print(np.max(arr))

#random no
print(np.random.rand(3,4))

#matrix multiplication
b = np.array([3,4])
print(np.dot(np.array([1,2]),b))


