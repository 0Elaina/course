from pathlib import Path

import graphviz
import pandas as pd
from sklearn import tree
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

OUT_DIR = Path(__file__).resolve().parent


def build_and_plot(data, columns, sample, filename):
    df = pd.DataFrame(data, columns=columns)
    X, y = df.iloc[:, :-1], df.iloc[:, -1]

    pipe = make_pipeline(
        OneHotEncoder(),
        tree.DecisionTreeClassifier(criterion="entropy", random_state=0),
    )
    pipe.fit(X, y)

    pred = pipe.predict(pd.DataFrame([sample], columns=columns[:-1]))[0]
    print(f"{filename} 预测 {sample} -> {pred}")

    dot_data = tree.export_graphviz(
        pipe[-1],
        out_file=None,
        feature_names=pipe[0].get_feature_names_out(),
        class_names=pipe[-1].classes_,
        filled=True,
        rounded=True,
        fontname="SimHei",
    )
    graphviz.Source(dot_data).render(OUT_DIR / filename, format="png", cleanup=True)


# 1. 购买电脑案例（韩家炜教材经典14条数据）
computer_data = [
    ["<=30", "高", "否", "一般", "否"],
    ["<=30", "高", "否", "优秀", "否"],
    ["31~40", "高", "否", "一般", "是"],
    [">40", "中", "否", "一般", "是"],
    [">40", "低", "是", "一般", "是"],
    [">40", "低", "是", "优秀", "否"],
    ["31~40", "低", "是", "优秀", "是"],
    ["<=30", "中", "否", "一般", "否"],
    ["<=30", "低", "是", "一般", "是"],
    [">40", "中", "是", "一般", "是"],
    ["<=30", "中", "是", "优秀", "是"],
    ["31~40", "中", "否", "优秀", "是"],
    ["31~40", "高", "是", "一般", "是"],
    [">40", "中", "否", "优秀", "否"],
]
build_and_plot(
    computer_data,
    ["年龄", "收入", "学生", "信用等级", "购买电脑"],
    ["<=30", "中", "是", "一般"],
    "buy_computer_tree",
)

# 2. 不同天气下的打棒球案例（复用 决策树3.py 的14条数据）
baseball_data = [
    ["晴", "热", "高", "否", "否"],
    ["晴", "热", "高", "是", "否"],
    ["阴", "热", "高", "否", "是"],
    ["雨", "温", "高", "否", "是"],
    ["雨", "凉爽", "中", "否", "是"],
    ["雨", "凉爽", "中", "是", "否"],
    ["阴", "凉爽", "中", "是", "是"],
    ["晴", "温", "高", "否", "否"],
    ["晴", "凉爽", "中", "否", "是"],
    ["雨", "温", "中", "否", "是"],
    ["晴", "温", "中", "是", "是"],
    ["阴", "温", "高", "是", "是"],
    ["阴", "热", "中", "否", "是"],
    ["雨", "温", "高", "是", "否"],
]
build_and_plot(
    baseball_data,
    ["天气", "温度", "湿度", "风力", "打棒球"],
    ["雨", "温", "高", "是"],
    "play_baseball_tree",
)
