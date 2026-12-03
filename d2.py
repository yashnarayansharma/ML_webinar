# import numpy as np
# import time
# # arr=np.array([1,2,3,4,5,6])
# print(arr[-5])
# y=np.ones(5)
# print(y)
# y=np.linspace(1,100,25)
# print(y)
import numpy as np
import time
# nums = list(range(1_000_000))
# arr = np.arange(1_000_000)
# t0 = time.time(); sum(nums); print("list :", time.time()-t0)
# # t0 = time.time(); arr.sum(); print("numpy:", time.time()-t0)
# m=np.array([10,20,30,40,50])
# print(m)

# m=np.array([[1,2,3],
#            [4,5,6]])
# print(m.shape)
# print(m.ndim)
# print(m.dtype)
# print(m.size)

# a=np.arange(0,51,5)
# v=np.linspace(5,50,10)
# print(a)
# print(v)

# x=v.reshape(2,5)
# print(x)
# print(x.shape)
# print(x.ndim)
# print(x.dtype)

# a = np.array([10, 20, 30, 40, 50])
# a[0] # 10 first
# a[-1] # 50 last
# a[1:4] # [20 30 40] from 1 up to (not including) 4
# a[:3] # [10 20 30]
# a[::2] # [10 30 50] every second element
# m = np.array([[1, 2, 3],
# [4, 5, 6]])
# m[0, 2] # 3 row 0, column 2
# m[:, 1] # [2 5] every row, column 1 -> one feature
# m[1, :] # [4 5 6] row 1, all columns -> one sample
# 
# scores = np.array([45, 82, 67, 91, 38, 74])
# mask = scores >= 60
# print(mask) # [False True True True False True]
# print(scores[mask]) # [82 67 91 74] only the passing scores
# print(scores[scores >= 60].mean()) # 78.5
# # combine conditions: use & and |, and bracket each one
# mid = scores[(scores >= 60) & (scores < 85)]
# print(mid) # [82 67 74]


# a=np.array([10,120,103,1003])
# v= a>100
# print(v)
# print(a[v])

# a=np.arange(100)
# # v=a>23
# # print(v)
# print(a[(a>23) & (a<92)])

# # print( a[v].mean())


marks = np.array([45, 82, 67, 91, 38, 74, 59, 88])
print(marks>=60)
print((marks >= 60).sum())
print((marks[marks>=60]).sum())
print(marks[marks>=60].mean())
print(marks[(marks>=60)&(marks<85)])