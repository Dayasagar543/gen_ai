from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import numpy as np


x=np.array([[1],[2],[3],[8],[10]])
y=np.array([1,3,12,25,27])

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.4,random_state=42)

model=LinearRegression()
model.fit(x_train,y_train)
predict=model.predict(x_test)

print(r2_score(y_test,predict))

