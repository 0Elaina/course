"""
第三题：电影评分分析（20 分）
数据集：03_电影评分.csv
1. 读取文件，筛选电影名称包含“1”的记录。（3 分）
2. 筛选同时满足以下条件的电影：
   - 上映年份 >= 2020
   - 评分 >= 8.0
   （3 分）
3. 对电影进行排序：
   - 首先按照评分降序
   - 评分相同时按照评价人数降序
   - 输出排序后的前 10 部电影
   （4 分）
4. 按电影类型分组，统计：
   - 每种类型的电影数量
   - 每种类型的平均评分
   （4 分）
5. 计算电影评分与片长分钟之间的
   皮尔逊相关系数。（3 分）
6. 绘制电影评分与片长分钟的散点图。（3 分）
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(Path(__file__).parents[1] / "data" / "03_电影评分.csv")
print(df.head())

df_contains_1 = df[df["电影名称"].str.contains("1")]
print(df_contains_1.head())

df_filter_q2 = df[(df["上映年份"] >= 2020) & (df["评分"] >= 8.0)]
print(df_filter_q2.head())

df_top10 = df.sort_values(by=["评分", "评价人数"], ascending=[False, False]).head(10)
print(df_top10)

df_group = df.groupby("类型").agg(
    电影数量=("电影名称", "count"), 平均评分=("评分", "mean")
)
print(df_group.head())

corr = df["评分"].corr(df["片长分钟"], method="pearson")  # pyright: ignore
print(f"{corr:.2f}")

plt.rc("font", family="Maple Mono NF CN")
plt.scatter(df["评分"], df["片长分钟"])
plt.xlabel("评分")
plt.ylabel("片长分钟")
plt.show()
