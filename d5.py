import numpy as np
# prices=np.array([120,340,250,90])
# prices*2
# prices+10
# prices/100

# gst=prices*0.18

# total= prices+gst
# print(total)
# print(prices.mean(),prices.max(),prices.std().round(2))

# a=np.array([10,20,30])
# print(a+5)
# print(a*2)
# print(a/10)


# a = np.array([10, 20, 30]) # shape (3,)
# c= a.reshape(3, 1) + np.array(([0, 1, 2]))
# print(c)



# a = np.array([10, 20, 30])
# print(a.shape)
# print(a.reshape(3, 1)+np.array([0, 1, 2]))


# # (3, 1)
# # + (3,) -> treated as (1, 3)
# # = (3, 3)

# # ques normalise a table by hand
# m=np.arange(12).reshape(3,4)
# print(m)
# # print(m.mean(axis=1))
# print(m.std(axis=0))
# z=(m-m.mean(axis=0))/m.std(axis=0)
# # print(z.mean(axis=0))

# a=np.array([10,20,30])
# print(np.where(a>15,1,0))
# print(a.reshape(-1,1))



# a=np.arange(12)
# print(a.reshape(-1,1))
# p=(a.reshape(1,-1))
# print(p)
# print(p.shape)

# a=np.random(0,100)
# print(a)

# rng = np.random.default_rng(42)
# print(rng.integers(0, 100, 5) )
# # print(rng)


# rng=np.random.default_rng(5)
# print(rng.integers(low=1, high=101,size=10))
# print(np.random.uniform(1, 12, 34))

# data = np.genfromtxt("students.csv", delimiter=",", skip_header=1)
# hours = data[:, 0]
# print(hours)

# import pandas as pd
# df=pd.read_csv("stu.csv")
# print(df)

# a=np.arange(10, 101, 10)
# print(a)
# print(a.shape,a.dtype)
# print(a.reshape(2,5))



# temps = np.array([28.5, 31.2, 35.8, 29.1, 33.4,
# 27.9, 36.2, 30.0, 34.7, 26.3])
# a=(temps[temps>30])
# print((temps>30).sum())
# print(a, "\n" ,a.mean())
# print(temps[(temps>29) & (temps<34)])

# g = np.arange(1, 17).reshape(4, 4)
# print(g)


# print(g[2])



# # print(g[-2,:])
# print(g[0::3,0::1])


# rng = np.random.default_rng(7)
# m = rng.integers(10, 100, (5, 3)).astype(float)
# b=((m-m.mean(axis=0))/m.std(axis=0))
# print(b.mean(axis=0))
# print(b.std(axis=0))



# marks = np.array([38, 72, 45, 19, 88, 40, 61, 29, 95, 55])
# a=(np.where(marks>=40,1,0))
# print(a.sum())
# print((a.sum()/len(marks))*100)

# scores = np.array([[78, 85, 62],
# [90, 71, 88],
# [55, 64, 70],
# [82, 93, 79]])
# # rows = students, columns = subjects
# print(scores.sum(axis=1))
# print(scores.mean(axis=0))
# print((scores.sum(axis=1)).argmax())
# print((scores.mean(axis=0)).argmin())


# clip the outliers
# rng = np.random.default_rng(1)
# d = rng.normal(50, 10, (8, 3))
# d[2, 1] = 150.0 
# d[6, 0] = -40.0 
# me=d.mean(axis=0)
# print(me)
# ssd=d.std(axis=0)
# print(ssd)
# a=d-me
# mask=(np.abs(a)>2*ssd)
# print(mask)
# print(d[mask])
# print(np.where(mask))
# cleaned=(np.where(np.abs(a)>2*ssd,me,d))
# print(cleaned)
# print(cleaned.shape)
# print(cleaned.mean(axis=0))
# print(cleaned.std(axis=0))


# # a multiplication table with no loops
# v=np.arange(1,7)
# print(v*v.reshape(-1,1))


# fill the gaps
# a = np.array([[ 1., 2., np.nan],
# [ 4., np.nan, 6.],
# [np.nan, 8., 9.],
# [10., 11., 12.]])
# c=(np.nanmean(a,axis=0))
# y=(np.where(np.isnan(a),c,a))
# print(np.isnan(y).any())

# # print(np.isnan(a))
# # c=(np.where(np.isnan(a),0,a))
# # print(c.mean(axis=0))

# the longest streak

rng = np.random.default_rng(42)
x = rng.normal(0, 1, 1000)
c=np.mean(x,axis=0)
y=(np.where((x)>c,1,0))
# print(y)
paas=(np.pad(y,(1,1)))
dd=np.diff(paas)
print(dd)
starts = np.flatnonzero(dd == 1)
ends = np.flatnonzero(dd == -1)
print(starts)
print(ends)
wq=((ends-starts))
y=(wq.argmax())
rng = np.random.default_rng(42)
x = rng.normal(0, 1, 1000)
c=np.mean(x,axis=0)
y=(np.where((x)>c,1,0))
# print(y)
paas=(np.pad(y,(1,1)))
dd=np.diff(paas)
print(dd)
starts = np.flatnonzero(dd == 1)
ends = np.flatnonzero(dd == -1)
print(starts)
print(ends)
wq=((ends-starts))
rng = np.random.default_rng(42)
x = rng.normal(0, 1, 1000)
c=np.mean(x,axis=0)
y=(np.where((x)>c,1,0))
# print(y)
paas=(np.pad(y,(1,1)))
dd=np.diff(paas)
print(dd)
starts = np.flatnonzero(dd == 1)
ends = np.flatnonzero(dd == -1)
print(starts)
print(ends)
wq=((ends-starts))
longest_index = wq.argmax()
longest_length = wq[longest_index]
starting_index = starts[longest_index]
print(longest_length)
print(starting_index)