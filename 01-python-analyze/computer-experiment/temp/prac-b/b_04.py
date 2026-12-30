# type: ignore
"""
2.1 读取cj_2016.xlsx中的数据。
2 求出期末成绩平均分
3 求出去除缓考和补考的平均分（单元格为空可以用pd.isnull(df["col_name"])判断）
4 新增加一列成绩等级，60分及以上为及格，否则不及格
5 统计出成绩最好的十个班
6 统计出成绩最好的三个专业
7 做出成绩分布的直方图
8 以上题目代码粘贴在答案处。
"""

import matplotlib.pyplot as plt
import pandas as pd

# 1. 读取数据
df = pd.read_excel("data/cj_2016.xlsx")

# 2. 求出期末成绩平均分
print("期末成绩平均分：", df["期末成绩"].mean())

# 3. 求出去除缓考和补考的平均分（备注为空即为正常考试）
valid_df = df[pd.isnull(df["备注"])]
print("去除缓考和补考平均分：", valid_df["期末成绩"].mean())

# 4. 新增成绩等级列
df["成绩等级"] = "不及格"
df.loc[df["期末成绩"] >= 60, "成绩等级"] = "及格"

# 5. 统计成绩最好的十个班
print(valid_df.groupby("班级")["期末成绩"].mean().nlargest(10))

# 6. 统计成绩最好的三个专业
print(valid_df.groupby("专业")["期末成绩"].mean().nlargest(3))

# 7. 做出成绩分布的直方图
plt.rcParams["font.sans-serif"] = ["SimHei"]  # 防止中文乱码
plt.hist(valid_df["期末成绩"], bins=10, edgecolor="black")
plt.title("期末成绩分布直方图")
plt.xlabel("期末成绩")
plt.ylabel("人数")
plt.show()
