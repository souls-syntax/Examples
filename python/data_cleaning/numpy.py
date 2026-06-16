import numpy as np

# --- Creating arrays ---
a = np.array([1, 2, 3])  # from list
b = np.zeros((3, 4))  # 3x4 matrix of zeros
c = np.ones((2, 3))  # 3x4 matrix of ones
d = np.eye(3)  # 3x3 identity matrix
e = np.arange(0, 10, 2)  # [0, 2, 4, 6, 8] like range()
f = np.linspace(0, 1, 5)  # 5 evenly spaced points between 0 and 1
g = np.random.rand(3, 3)  # 3x3 matrix of random floats [0, 1)
h = np.random.randint(0, 10, size=(3, 3))  # 3x3 matrix of random ints

# --- Shape manipulation ---
a = np.arange(12)
a.reshape(3, 4)  # 1D to 2D, total elements must match
a.reshape(3, -1)  # -1 means numpy figures out that dimension
a.flatten()  # always returns a copy
a.ravel()  # returns a view if possible, faster
a.T  # transpose

# --- Indexing ---
a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
a[0]  # first row
a[:, 1]  # second column
a[1, 2]  # row 1, col 2
a[0:2, 1:3]  # slicing, returns view not copy
a[a > 5]  # boolean indexing, returns 1D array of matching values
a[[0, 2]]  # fancy indexing, rows 0 and 2

# --- Math ops ---
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
a + b  # elementwise
a * b  # elementwise, NOT matrix multiply
a @ b  # dot product / matrix multiply
np.dot(a, b)  # same as @
np.sqrt(a)  # elementwise sqrt
np.exp(a)  # elementwise e^x
np.log(a)  # elementwise natural log

# --- Aggregations ---
a = np.array([[1, 2, 3], [4, 5, 6]])
a.sum()  # sum of all elements
a.sum(axis=0)  # sum along columns
a.sum(axis=1)  # sum along rows
a.mean()
a.std()
a.min(), a.max()
a.argmin(), a.argmax()  # index of min/max

# --- Broadcasting ---
a = np.ones((3, 3))
b = np.array([1, 2, 3])
a + b  # b is broadcast across each row of a
# rule: dimensions are compared right to left, must be equal or one of them is 1

# --- Stacking ---
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
np.vstack([a, b])  # stack vertically, (2, 3)
np.hstack([a, b])  # stack horizontally, (6,)
np.stack([a, b], axis=0)  # new axis, (2, 3)

# --- Useful utilities ---
np.unique(a)  # unique elements
np.sort(a)  # returns sorted copy
np.argsort(a)  # indices that would sort the array
np.clip(a, 0, 5)  # clamp values between 0 and 5
np.where(a > 2, a, 0)  # if condition, x, else y -- elementwise ternary
np.isnan(a).any()  # check for NaNs
np.nan_to_num(a)  # replace NaN with 0, inf with large number
