"""
第四题：城市天气变化（20 分）
数据集：04_城市天气.csv
1. 读取 CSV 文件，将“日期”列转换为
   datetime 日期时间类型。（3 分）
2. 新增“温差”列：
   温差 = 最高气温 - 最低气温
   （2 分）
3. 筛选城市为“合肥”的数据：
   - 按最高气温降序排序
   - 输出最高气温最大的 5 天
   （3 分）
4. 根据日期新增“月份”列：
   - 按城市和月份进行分组
   - 统计每个城市每个月的平均最高气温
   （4 分）
5. 统计每个城市降水量超过 10 的天数。（3 分）
6. 绘制合肥每月平均最高气温的折线图：
   - 横坐标为月份
   - 纵坐标为平均最高气温
   （5 分）
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(Path(__file__).parents[1] / "data" / "04_城市天气.csv")
print(df.head())
df["日期"] = pd.to_datetime(df["日期"])
print(df["日期"].dtype)

df["温差"] = df["最高气温"] - df["最低气温"]
print(df.head())

df_temp_top5 = (
    df[df["城市"] == "合肥"].sort_values(by="最高气温", ascending=False).head()  # pyright: ignore
)
print(df_temp_top5)

df["月份"] = df["日期"].dt.month
print(df.head())
month_avg_temp = (
    df.groupby(["城市", "月份"])["最高气温"].mean().rename({"最高气温": "平均最高气温"})  # pyright: ignore
)
print(month_avg_temp.head())

out_10_days = df[df["降水量"] > 10].groupby("城市").size()
print(out_10_days)

df_hf = month_avg_temp.loc["合肥"]
plt.rc("font", family="Maple Mono NF CN")
plt.plot(df_hf.index, df_hf.values)
plt.show()
