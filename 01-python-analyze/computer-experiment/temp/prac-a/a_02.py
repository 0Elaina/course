# type: ignore
"""
第二题：电商订单与商品关联（20 分）
数据集：02_订单记录.csv、02_商品信息.csv
1. 读取两张 CSV 表，分别输出前 5 行。（2 分）
2. 根据“商品编号”字段合并订单表和商品信息表。（4 分）
3. 新增“订单金额”列：
   订单金额 = 单价 × 数量
   （2 分）
4. 筛选订单状态为“已完成”的记录：
   - 按地区统计销售总额
   - 按销售总额降序排列
   （4 分）
5. 生成销售额透视表：
   - 行：地区
   - 列：商品类别
   - 值：销售总额
   - 缺失值填充为 0
   （4 分）
6. 绘制已完成订单各商品类别销售总额的柱状图。（4 分）
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

data_path_d = Path(__file__).parents[1] / "data" / "02_订单记录.csv"
data_path_s = Path(__file__).parents[1] / "data" / "02_商品信息.csv"
dfd = pd.read_csv(data_path_d)
dfs = pd.read_csv(data_path_s)

print(dfd.head())
print(dfs.head())

df = pd.merge(dfd, dfs, on="商品编号")
df["订单金额"] = df["单价"] * df["数量"]
print(df.head())

df_com = df[df["订单状态"] == "已完成"]
print(df_com.head())

region_sales = df_com.groupby("地区")["订单金额"].sum().sort_values(ascending=False)
print(f"地区销售总额: \n{region_sales}")

sales_pivot = pd.pivot_table(
    df_com,
    index="地区",
    columns="商品类别",
    values="订单金额",
    aggfunc="sum",
    fill_value=0,
)
print(f"销售额透视表: \n{sales_pivot}")

df_com_category = df_com.groupby("商品类别")["订单金额"].sum()
print(df_com_category)

plt.rc("font", family="Maple Mono NF CN")
plt.bar(df_com_category.index, df_com_category.values)
plt.show()
