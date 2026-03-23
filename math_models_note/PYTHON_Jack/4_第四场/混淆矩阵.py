import pandas as pd         
df1 = pd.read_csv('data/iris.csv')

from sklearn.model_selection import train_test_split
X1 = df1.drop('class', axis=1) #pandas 中axis=0表示对行操作，axis=1表示对列操作，注意区分
y1 = df1['class']
X1_train, X1_test, y1_train, y1_test = train_test_split(X1, y1, test_size=0.2, random_state=2020)

from sklearn.svm import SVC #支持向量机模型
model1 = SVC()
model1.fit(X1_train, y1_train)
y1_pred = model1.predict(X1_test)

from matplotlib import pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
mat = confusion_matrix(y1_test, y1_pred, labels=['setosa', 'versicolor', 'virginica'])
fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(mat, annot=True, fmt='d', cmap='OrRd', square=True,
            xticklabels=['setosa', 'versicolor', 'virginica'], 
            yticklabels=['setosa', 'versicolor', 'virginica'],
            ax=ax)
ax.set_xlabel('Predicted label')
ax.set_ylabel('True label')
plt.show()