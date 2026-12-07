import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "studyhours" : [1, 2, 3, 4, 5, 6],
    "marks" : [30, 40, 50, 60, 70, 80]
}

df=pd.DataFrame(data)

X=df[["studyhours"]]
y=df["marks"]

model=LinearRegression()
model.fit(X,y)

prediction=model.predict(pd.DataFrame({"studyhours":[7]}))

print("Predicted Marks:", prediction[0])