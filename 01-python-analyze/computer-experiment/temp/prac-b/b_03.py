# type: ignore

"""
1. 读取gailv01. xls或gailv01.csv中的数据。
2. 增加一列备注，分数为空的备注为缺考，分数为0.1的备注为缓考
3. 求出去除缓考和缺考的平均分（单元格为空可以用pd.isnull(df[”col2name”])判断）
4. 新增一列成绩等级，默认都为C，然后80及以上设置为A，60-79设置为B
5. 统计出成绩最好的三个班
6. 统计各个学院的学生人数
7.做饼图展示各学院人数比例
"""

import matplotlib.pyplot as plt
import pandas as pd

# 1. 读取数据（如果是csv则改为 pd.read_csv("data/gailv01.csv")）
df = pd.read_excel("data/gailv01.xls")

# 2. 增加备注列
df["备注"] = ""
df.loc[pd.isnull(df["分数"]), "备注"] = "缺考"
df.loc[df["分数"] == 0.1, "备注"] = "缓考"

# 3. 求去除缓考和缺考的平均分
valid_df = df[~pd.isnull(df["分数"]) & (df["分数"] != 0.1)]
print("平均分：", valid_df["分数"].mean())

# 4. 新增成绩等级列（先设60以上为B，再用80以上覆盖为A，少写一个条件）
df["成绩等级"] = "C"
df.loc[df["分数"] >= 60, "成绩等级"] = "B"
df.loc[df["分数"] >= 80, "成绩等级"] = "A"

# 5. 统计成绩最好的三个班
print(valid_df.groupby("班级")["分数"].mean().nlargest(3))

# 6. 统计各个学院的学生人数
counts = df["院系"].value_counts()
print(counts)

# 7. 做饼图展示各学院人数比例
plt.rcParams["font.sans-serif"] = ["SimHei"]  # 防止中文乱码
plt.pie(counts, labels=counts.index, autopct="%.1f%%")
plt.title("各学院人数比例")
plt.show()
