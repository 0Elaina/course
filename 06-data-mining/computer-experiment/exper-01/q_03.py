from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.rcParams["font.sans-serif"] = ["SimHei"]

# 导入数据
df = pd.read_csv(Path(__file__).parent / "iris.csv")

# 绘制小提琴图
plt.figure(figsize=(8, 6), dpi=100)
sns.violinplot(data=df, x="variety", y="petal.length")

# 设置标题与坐标轴标签
plt.title("鸢尾花花瓣长度小提琴图", fontsize=16)
plt.xlabel("品种", fontsize=12)
plt.ylabel("花瓣长度 (cm)", fontsize=12)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(Path(__file__).parent / "q_03_violin.png")
plt.show()
