"""
1. 读取gailv01. xls或gailv01.csv中的数据。
2. 增加一列备注，分数为空的备注为缺考，分数为0.1的备注为缓考
3. 求出去除缓考和缺考的平均分（单元格为空可以用pd.isnull(df[”col2name”])判断）
4. 新增一列成绩等级，默认都为C，然后80及以上设置为A，60-79设置为B
5. 统计出成绩最好的三个班
6. 统计各个学院的学生人数
7.做饼图展示各学院人数比例
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

data_path = Path(__file__).parent / "data" / "gailv01.xls"
df = pd.read_excel(data_path)

print(df.columns.tolist())
print(df.head())

score_col = "分数"

# 增加备注列
df["备注"] = "正常"
df.loc[pd.isnull(df[score_col]), "备注"] = "缺考"
df.loc[df[score_col] == 0.1, "备注"] = "缓考"

# 求去除缓考和缺考后的平均分
valid_df = df[~pd.isnull(df[score_col]) & (df[score_col] != 0.1)]
avg_score = valid_df[score_col].mean()
print(f"去除缓考和缺考后的平均分: {avg_score:.2f}")

# 新增成绩等级列
df["成绩等级"] = "C"
df.loc[(df[score_col] >= 60) & (df[score_col] < 80), "成绩等级"] = "B"
df.loc[df[score_col] >= 80, "成绩等级"] = "A"
print("\n成绩等级分布：")
print(df["成绩等级"].value_counts())

# 统计出成绩最好的三个班
class_col = "班级"
top3_classes = valid_df.groupby(class_col)[score_col].mean().nlargest(3)  # pyright: ignore
print("\n成绩最好的三个班：")
print(top3_classes.round(2))

# 统计各个学院（院系）的学生人数
college_col = "院系"
college_counts = df[college_col].value_counts()
print("\n各个学院的学生人数：")
print(college_counts)

# 做饼图展示各学院人数比例
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

total_students = college_counts.sum()
legend_labels = [
    f"{name} ({count}人, {count / total_students:.1%})"
    for name, count in college_counts.items()
]

fig, ax = plt.subplots(figsize=(10, 7))
wedges, _, _ = ax.pie(
    college_counts.values,  # pyright: ignore
    autopct=lambda pct: f"{pct:.1f}%" if pct >= 2 else "",
    startangle=90,
    pctdistance=0.75,
)
ax.legend(
    wedges,
    legend_labels,
    title="各学院人数及比例",
    loc="center left",
    bbox_to_anchor=(1, 0.5),
)
ax.set_title("各学院学生人数比例")
ax.axis("equal")
plt.tight_layout()
plt.savefig(Path(__file__).parent / "college_pie.png", dpi=150, bbox_inches="tight")
plt.show()
