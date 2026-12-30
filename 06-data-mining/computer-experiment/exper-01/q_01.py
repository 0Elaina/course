from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path(__file__).resolve().parent


def plot_task1() -> None:
    """绘制 Z = 50 * sin(x^2 + y^2) 在 x, y ∈ [-2, 20] 上的三维曲面图"""
    x = np.linspace(-2, 20, 200)
    y = np.linspace(-2, 20, 200)
    X, Y = np.meshgrid(x, y)
    Z = 50 * np.sin(X**2 + Y**2)

    fig = plt.figure(figsize=(9, 6), dpi=120)
    ax = fig.add_subplot(111, projection="3d")
    surf = ax.plot_surface(X, Y, Z, cmap="viridis", edgecolor="none")
    fig.colorbar(surf, ax=ax, shrink=0.6, aspect=15, label="Z")

    ax.set_title(r"$Z = 50\sin(x^2 + y^2)$ 三维图 ($x, y \in [-2, 20]$)", fontsize=14)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "q_01_1_3d.png")


def plot_task2() -> None:
    """绘制张三 2019 年家庭开销的饼状图、柱状图和各季度堆叠柱状图"""
    data = {
        "蔬菜": [1350, 1500, 1330, 1550, 900, 1400, 980, 1100, 1370, 1250, 1000, 1100],
        "水果": [400, 600, 580, 620, 700, 650, 860, 900, 880, 900, 600, 600],
        "肉类": [480, 700, 370, 440, 500, 400, 360, 380, 480, 600, 600, 400],
        "日用": [1100, 1400, 1040, 1300, 1200, 1300, 1000, 1200, 950, 1000, 900, 950],
        "衣服": [650, 3500, 0, 300, 300, 3000, 1400, 500, 800, 2000, 0, 0],
        "旅游": [4000, 1800, 0, 0, 0, 0, 0, 4000, 0, 0, 0, 0],
        "随礼": [0, 4000, 0, 600, 0, 1000, 600, 1800, 800, 0, 0, 1000],
    }
    months = [f"{i}月" for i in range(1, 13)]
    df = pd.DataFrame(data, index=months).T
    category_total = df.sum(axis=1)

    # 1. 各类别支出饼状图
    plt.figure(figsize=(8, 6), dpi=120)
    plt.pie(
        category_total,
        labels=category_total.index,  # pyright: ignore
        autopct="%1.1f%%",
        startangle=90,
    )
    plt.title("2019年张三家庭各类别支出占比（饼状图）", fontsize=14)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "q_01_2_pie.png")

    # 2. 各类别支出柱状图
    plt.figure(figsize=(8, 5), dpi=120)
    bars = plt.bar(category_total.index, category_total.values, color="#2a9d8f")  # pyright: ignore
    plt.bar_label(bars, padding=3)
    plt.title("2019年张三家庭各类别全年总支出（柱状图）", fontsize=14)
    plt.xlabel("支出类别")
    plt.ylabel("金额（元）")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "q_01_3_bar.png")

    # 3. 每个类别在每个季度的堆叠柱状图
    quarterly = pd.DataFrame(
        {
            "第一季度": df[["1月", "2月", "3月"]].sum(axis=1),
            "第二季度": df[["4月", "5月", "6月"]].sum(axis=1),
            "第三季度": df[["7月", "8月", "9月"]].sum(axis=1),
            "第四季度": df[["10月", "11月", "12月"]].sum(axis=1),
        }
    )
    ax = quarterly.plot(kind="bar", stacked=True, figsize=(9, 6), colormap="Set2")
    ax.set_title("2019年各类别在各季度的支出分布（堆叠柱状图）", fontsize=14)
    ax.set_xlabel("支出类别")
    ax.set_ylabel("金额（元）")
    plt.xticks(rotation=0)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "q_01_4_stacked_bar.png", dpi=120)


if __name__ == "__main__":
    plot_task1()
    plot_task2()
    plt.show()
