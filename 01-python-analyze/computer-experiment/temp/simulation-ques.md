# Q

```plaintext
折线图：plt.plot(x, y)
柱状图：plt.bar(x, y)
条形图：plt.barh(x, y)
饼图：plt.pie(vals, labels=labels, autopct="%.1f%%")
直方图：plt.hist(data, bins=10)
散点图：plt.scatter(x, y)
箱线图：plt.boxplot(data)
```

# Q1

```python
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
top3_classes = valid_df.groupby(class_col)[score_col].mean().nlargest(3)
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
    college_counts.values,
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
```

# Q2

```python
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

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# 读取数据
data_path = Path(__file__).parent / "data" / "cj_2016.xlsx"
df = pd.read_excel(data_path, engine="openpyxl")

print("列名：", df.columns.tolist())
print(df.head())

# 求出期末成绩平均分
raw_avg = df["期末成绩"].mean()
print(f"\n期末成绩平均分: {raw_avg:.2f}")

# 求出去除缓考和补考的平均分
valid_df = df[pd.isnull(df["备注"])].copy()
valid_avg = valid_df["期末成绩"].mean()
print(f"去除缓考和缺考/补考后的平均分: {valid_avg:.2f}")

# 新增加一列成绩等级，60分及以上为及格，否则不及格
df["成绩等级"] = "不及格"
df.loc[df["期末成绩"] >= 60, "成绩等级"] = "及格"
print("\n成绩等级分布：")
print(df["成绩等级"].value_counts())

# 统计出成绩最好的十个班
top10_classes = valid_df.groupby("班级")["期末成绩"].mean().nlargest(10)
print("\n成绩最好的十个班：")
print(top10_classes.round(2))

# 统计出成绩最好的三个专业
valid_df["专业"] = valid_df["班级"].str.replace(r"\d+-\d+$", "", regex=True)
top3_majors = valid_df.groupby("专业")["期末成绩"].mean().nlargest(3)
print("\n成绩最好的三个专业：")
print(top3_majors.round(2))

# 做出成绩分布的直方图
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

fig, ax = plt.subplots(figsize=(9, 6))
ax.hist(
    valid_df["期末成绩"],
    bins=range(0, 105, 5),
    edgecolor="black",
    alpha=0.8,
)
ax.axvline(60, color="red", linestyle="--", linewidth=1.2, label="及格线 (60分)")
ax.axvline(
    valid_avg,
    color="orange",
    linestyle="--",
    linewidth=1.2,
    label=f"平均分 ({valid_avg:.2f}分)",
)
ax.set_title("期末成绩分布直方图（去除缓考与缺考）")
ax.set_xlabel("期末成绩")
ax.set_ylabel("学生人数")
ax.set_xticks(range(0, 105, 10))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
plt.tight_layout()
plt.savefig(Path(__file__).parent / "score_hist.png", dpi=150)
plt.show()
```
