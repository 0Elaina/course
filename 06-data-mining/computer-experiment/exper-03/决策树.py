import numpy as np
from sklearn import tree
X = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 1],
                  [1, 0, 0], [1, 0, 1], [1, 1, 0], [1, 1, 1]])
y = [0, 1, 1, 1, 2, 3, 3, 4]

clf = tree.DecisionTreeClassifier(max_depth=5,random_state=666)

clf.fit(X, y)


'''DecisionTreeClassifier(class_weight=None, criterion='entropy',

            max_depth=NONE,

            max_features=None, max_leaf_nodes=None,

            min_impurity_decrease=0.0, min_impurity_split=None,

            min_samples_leaf=1, min_samples_split=2,

            min_weight_fraction_leaf=0.0, presort=False,

            random_state=None, splitter='best')'''

clf.predict([[1, 0, 0]])
#array([2])
import graphviz
#import os
#os.environ["PATH"] += os.pathsep + 'C:/Program Files (x86)/Graphviz2.38/bin/'

dot_data = tree.export_graphviz(clf, out_file=None)
graph = graphviz.Source(dot_data)
graph.render('result')