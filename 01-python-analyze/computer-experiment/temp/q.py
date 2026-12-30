from pathlib import Path

import pandas as pd
from matplotlib import pyplot as plt

df1 = pd.read_csv(Path(__file__).parent / "data" / "学生成绩数据.csv")
print(df1.shape)
print(df1.head())

df1["备注"] = "正常"
df1.loc[df1["期末成绩"].isnull(), "备注"] = "缺考"
df1.loc[df1["期末成绩"] == 0.1, "备注"] = "缓考"
print(df1.head())

condition = (df1["备注"] == "缺考") | (df1["备注"] == "缓考")
df2 = df1.drop(index=df1[condition].index)
print(df2.shape)

condition = df2["平时成绩"].isnull()
df2 = df2.drop(index=df2[condition].index)
print(df2.head())

df2["总评成绩"] = df2["平时成绩"] * 0.3 + df2["期末成绩"] * 0.7
df2["总评成绩"] = df2["总评成绩"].round(1)
print(df2.head(10))

df2_group = df2.groupby("学院")
df3 = df2_group
print(f"学生人数={df2_group.size()}")
print(f"平均总评成绩={df2_group['总评成绩'].mean()}")
print(f"平均考勤次数={df2_group['考勤次数'].mean()}")

df2_group_s_mean_top = (
    df2_group["总评成绩"].mean().sort_values(ascending=False).head(3)  # pyright: ignore
)
print(df2_group_s_mean_top)


plt.rc("font", family=["Maple Mono NF CN"])
plt.pie(df2_group.size(), autopct="%.1f%%")
plt.show()
