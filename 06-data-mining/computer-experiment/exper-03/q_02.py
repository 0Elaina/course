import numpy as np
import pandas as pd
from sklearn.naive_bayes import BernoulliNB, CategoricalNB, GaussianNB, MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OrdinalEncoder

# 1. 调用 BernoulliNB / GaussianNB / MultinomialNB，对比全正数、含 0、含负数 X 的运行结果
y = np.array([1, 1, 1, 2, 2, 2])
cases = {
    "全正数 X": (
        np.array([[1, 1], [2, 1], [3, 2], [4, 5], [5, 4], [6, 5]]),
        np.array([[2, 2]]),
    ),
    "含 0 分量 X": (
        np.array([[0, 0], [0, 1], [1, 0], [2, 2], [3, 2], [2, 3]]),
        np.array([[0, 1]]),
    ),
    "含负数 X": (
        np.array([[-1, -1], [-2, -1], [-3, -2], [1, 1], [2, 1], [3, 2]]),
        np.array([[-0.8, -1]]),
    ),
}

for name, (X, x_test) in cases.items():
    print(f"=== {name} ===")
    for cls in (BernoulliNB, GaussianNB, MultinomialNB):
        try:
            clf = cls().fit(X, y)
            pred = clf.predict(x_test)[0]
            proba = clf.predict_proba(x_test)[0].round(4)
            print(f"{cls.__name__:14s} -> 预测: {pred}, 概率: {proba}")
        except ValueError as e:
            print(f"{cls.__name__:14s} -> 报错: {e}")
    print()

# 2. 购买电脑案例预测 x = {age="<=30", income="medium", student="yes", credit_rating="fair"}
computer_data = [
    ["<=30", "high", "no", "fair", "no"],
    ["<=30", "high", "no", "excellent", "no"],
    ["31..40", "high", "no", "fair", "yes"],
    [">40", "medium", "no", "fair", "yes"],
    [">40", "low", "yes", "fair", "yes"],
    [">40", "low", "yes", "excellent", "no"],
    ["31..40", "low", "yes", "excellent", "yes"],
    ["<=30", "medium", "no", "fair", "no"],
    ["<=30", "low", "yes", "fair", "yes"],
    [">40", "medium", "yes", "fair", "yes"],
    ["<=30", "medium", "yes", "excellent", "yes"],
    ["31..40", "medium", "no", "excellent", "yes"],
    ["31..40", "high", "yes", "fair", "yes"],
    [">40", "medium", "no", "excellent", "no"],
]
cols = ["age", "income", "student", "credit_rating", "buys_computer"]
df = pd.DataFrame(computer_data, columns=cols)

pipe = make_pipeline(OrdinalEncoder(), CategoricalNB())
pipe.fit(df.iloc[:, :-1], df.iloc[:, -1])

x_new = pd.DataFrame([["<=30", "medium", "yes", "fair"]], columns=cols[:-1])
print("=== 购买电脑案例预测 ===")
print("类别顺序:", pipe[-1].classes_.tolist())
print("预测结果:", pipe.predict(x_new)[0])
print("预测概率:", pipe.predict_proba(x_new)[0].round(4))
