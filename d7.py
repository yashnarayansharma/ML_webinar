import pandas as pd
import numpy as np
d=pd.read_csv("students_raw.csv")
# toppers=d["prev_marks"]>75
# print(toppers)
# print(toppers.sum())
# print(d[toppers].head(6))
# print(d[d["prev_marks"]>75].head(6))


# every student who studied more than 8 hours
# print(d[d["hours_studied"]>8])
# print(d[d["hours_studied"]>8].shape[0])

# every student who failed
# print(d[d["passed"]==0].shape[0],"students failed and",d[d["passed"]==1].shape[0],"passed")
# print(d[d["passed"]==0].shape[0])


# every student from branch exactly cse
# print(d[d["branch"]=="CSE"])
# print(d[d["branch"]=="CSE"].shape[0])


# two conditions at once
# scored above 75 and studied for more than 6 hours(AND)
# p=d[d["prev_marks"]>75]
# q=d[d["hours_studied"]>6]
# # print(p)/

# print(d[(d["prev_marks"]>75) & (d["hours_studied"]>6)])
# print(d[(d["prev_marks"]>75) & (d["hours_studied"]>6)].shape[0])

# # OR
# print(d[(d["prev_marks"]>75) | (d["hours_studied"]>6)])
# print(d[(d["prev_marks"]>75) | (d["hours_studied"]>6)].shape[0])


# print(d.loc[d["prev_marks"] > 75, ["student_name", "prev_marks"]].head(4))



# student who studied more than 6 hours but still failed,how many
# a=d[(d["hours_studied"]>6) & (d["passed"]==0)]
# print(a.shape[0])
# print(a[["student_name","hours_studied"]])

# print(d[~d["branch"].isin(["cse","it"])])

#
# print(d[d["attendance"] > "75%"])
print(sorted(d["branch"].dropna().unique())[:8])
# c = d.dropna(subset=["hours_studied"])
# print(c)
print(sorted(d["branch"].dropna().unique())[:])