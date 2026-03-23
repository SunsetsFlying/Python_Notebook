import pandas as pd          # type: ignore

df = pd.read_csv('D:/文档/PYTHON教程/4_第四场/data/iris.csv')
new_df = df.head(100)

from sklearn.calibration import LabelEncoder

label_encoder = LabelEncoder()
new_df['class'] = label_encoder.fit_transform(new_df['class'])
new_df.head()


from sklearn.model_selection import train_test_split # type: ignore

X1 = new_df.drop('class', axis=1) #pandas 中axis=0表示对行操作，axis=1表示对列操作，注意区分
y1 = new_df['class']

X1_train, X1_test, y1_train, y1_test = train_test_split(X1, y1, test_size=0.2, random_state=2020)

from sklearn.svm import SVC #支持向量机模型

model1 = SVC()
model1.fit(X1_train, y1_train)
y1_pred = model1.predict(X1_test)

from sklearn.metrics import confusion_matrix
from sklearn import metrics
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.metrics import auc
import seaborn as sns
import matplotlib.pyplot as plt


# 虽然这个混淆矩阵是个 array 没有标签，但对应的标签就是按我下面labels的顺序排列的
mat = confusion_matrix(y1_test, y1_pred, labels=[1, 0])

# 计算AUC和ROC曲线下的面积(AUC value)和横坐标为fpr,纵坐标为tpr的点
auc_value = metrics.roc_auc_score(y1_test, y1_pred)
fpr, tpr, _ = metrics.roc_curve(y1_test, y1_pred)
roc_auc_point = auc(fpr, tpr)

fig, ax = plt.subplots(nrows=1, ncols=2, figsize=(15, 6))

sns.heatmap(mat, annot=True, square="equal", cmap="OrRd", ax=ax[0],
    xticklabels=["Y", "N"], 
    yticklabels=["Y", "N"])
ax[0].set_xlabel("Predict Labels")
ax[0].set_ylabel("Labels")
ax[0].set_title("Confusion Matrix")

ax[1].plot(fpr, tpr, color='darkorange', lw=2, label='ROC curve (area = %0.2f)' % roc_auc_point)
ax[1].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
ax[1].set_xlim([0.0, 1.0])
ax[1].set_ylim([0.0, 1.0])
ax[1].set_xlabel('False Positive Rate')
ax[1].set_ylabel('True Positive Rate')
ax[1].set_title('Receiver Operating Characteristic')
plt.legend(loc="lower right")
plt.show()