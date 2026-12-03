from itertools import count
import pandas as pd
# df=pd.read_csv("stu.csv")
# print(df)
# s=pd.Series([1,2,3,4,5])
# print(s[0])


# marks = pd.Series([85, 72, 90],
# index=["Aarav", "Priya", "Rohit"])
# print(marks["Priya"])
# print(marks.mean())

# dataframe

# df = ({
# "name": ["Aarav", "Priya", "Rohit", "Isha"],
# "branch": ["CSE", "IT", "CSE", "ECE"],
# "marks": [85, 72, 90, 64],
# })
# po=pd.DataFrame(df)
# print(po)


# a={

#     "city": ["japan","oslo","amsterdam"],
#     "state":["tokyo", "norway", "netherlands"],
#     "population": [13960000, 1448000, 1357000]

# }
# ps=pd.DataFrame(a)
# print(ps)
# print(ps.shape)
# print(ps.dtypes)
# print(ps["population"].mean())



a=pd.read_csv("students_raw.csv")
# print(a.head(10))
# print(a.tail(10))
# print(a.info())
# print(a.describe())
# print(a["student_name"].unique())
# print(a.iloc[4])
# print(a.loc[4])
# print(a.loc[0:4,"branch"])
# print(a.loc[0:4,["branch","student_name"]])






# df = pd.DataFrame({"score": [85, 92, 78]}, index=[10, 20, 30])

# print(df.loc[20, "score"])  # 92 — row labeled 20, column named "score"
# print(df.iloc[1, 0])        # 92 — second row, first column




#HomeWork 

# build a series of daily revenue for four days
# s=pd.Series([340,285,410,190], index=["Mon","Tue","Wed","Thu"])
# print(s)
# print(s["Wed"])
# print(s.mean())
# print(s.max())

# # A dataFrame by Hand
# playa=pd.DataFrame({
#     "player":["Rohit","Virat","Gill","Pant"],
#     "teams":["MI","RCB","GT","DC"],
#     "runs":[4200,6100,2800,3100],
#     "average":[31.5,48.2,44.9,35.6]
# })
# print(playa)

# print(playa.shape)
# print(playa.dtypes,playa.info())


# load the file and look at it
d=pd.read_csv("students_raw.csv")
# print(d.shape)
# print(d.head(3))
# print(d.tail(2))

# count the hole from info()
# print(d.info())
# print(d.isna().sum())

# # describe
# print(d.describe())

# one bracket or two
# a=d["prev_marks"]
# # print(a)
# print(type(a).__name__)
# c=d[["prev_marks"]]
# # print(c)
# print(type(c).__name__)
# print(d[["student_name","branch"]].head(3))


# # make loc and iloc disagree
# marks = pd.DataFrame(
# {"name": ["Aarav", "Priya", "Rohit", "Sneha"],
# "maths": [88, 74, 91, 66]},
# index=[2, 0, 3, 1])

# # print([marks.loc[0]])
# # print([marks.iloc[0]])
# print([marks["name"].loc[2]])
# # print([marks["name"].iloc[2]])
# print(marks.iloc[3])
# print(marks.loc[3])

# load less file on purpose
# a=(d[["student_name","branch","prev_marks"]].set_index(["student_name"]))
# print(a.shape,a.head(3))
# print(a.loc["Aarav Gupta"])

# find the text column without looking
# y=(d.select_dtypes(include=["number"]))
# q=(y.columns.tolist())
# print(q)
# print(len(q))
# p=d.select_dtypes(exclude=["number"])
# print(p.columns.tolist())
# print(len(p.columns))

# the slice that counts wrong
# print(d[["branch","prev_marks"]].loc[0:3])
# print(d[["branch","prev_marks"]].iloc[0:3])
# print(d.iloc[0:3][["branch","prev_marks"]])
# print(len(d.loc[0:3][["branch","prev_marks"]]))
# print(d.iloc[0:3][["branch","prev_marks"]])
# print(len(d.iloc[0:3][["branch","prev_marks"]]))

# print(d.iloc[0:3][["branch", "prev_marks"]])