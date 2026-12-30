"""
第一题：学生成绩诊断（20 分）
数据集：01_成绩诊断.csv

1. 读取文件，输出行数、列数和各列缺失值数量。（2 分）
2. 按学号识别并删除重复记录，保留第一次出现的记录。（3 分）
3. 将数学成绩超出 0～100 范围的值视为异常，
   改为缺失值。（3 分）
4. 计算清洗后数学成绩的：
   - 平均值
   - 中位数
   - 第 25 百分位数
   - 第 75 百分位数
   （4 分）
5. 新增“总分”列：
   - 总分 = 数学成绩 + 英语成绩
   - 数学或英语任一成绩缺失时，总分记为缺失
   - 输出总分最高的 5 名学生
   （4 分）
6. 绘制数学成绩的箱线图。（4 分）
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

data_path = Path(__file__).parents[1] / "data" / "01_成绩诊断.csv"
df = pd.read_csv(data_path)

rows, cols = df.shape
print(f"{rows}, {cols}")
print(df.isnull().sum())

print(df.drop_duplicates(subset=["学号"], keep="first").head())
df.loc[(df["数学成绩"] < 0) | (df["数学成绩"] > 100), "数学成绩"] = np.nan
print(df[["学号", "数学成绩"]])

math_mean = df["数学成绩"].mean()
math_median = df["数学成绩"].quantile(0.5)
math_q25 = df["数学成绩"].quantile(0.25)
math_q75 = df["数学成绩"].quantile(0.75)
print(f"数学成绩平均值：{math_mean:.2f}")
print(f"数学成绩中位数：{math_median:.2f}")
print(f"数学成绩第25百分位数：{math_q25:.2f}")
print(f"数学成绩第75百分位数：{math_q75:.2f}")


df["总分"] = df["数学成绩"] + df["英语成绩"]
df.loc[(df["数学成绩"].isnull()) | (df["英语成绩"].isnull()), "总分"] = np.nan
print(df.sort_values(by="总分", ascending=False).head())

plt.rc("font", family="Maple Mono NF CN")
plt.boxplot(df["数学成绩"].dropna())
plt.show()
