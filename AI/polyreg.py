import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

x=np.array([[1], [2], [3], [4], [5], [6]])
y=np.array([2, 5, 10, 17, 26, 37])

poly=PolynomialFeatures(degree=2)
x_poly=poly.fit_transform(x)

model=LinearRegression()
model.fit(x_poly,y)

newdata=np.array([[7]])
newpoly=poly.transform(newdata)

print("prediction:", model.predict(newpoly)[0])