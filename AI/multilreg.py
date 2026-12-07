import pandas as pd
from sklearn.linear_model import LinearRegression

data = {
    "size" : [500, 700, 900, 1100, 1300, 1500],
    "bedrooms" : [1, 2, 2, 3, 3, 4],
    "age" : [10, 8, 6, 5, 3, 2],
    "price" : [20, 30, 40, 50, 60, 70]
}

df=pd.DataFrame(data)

x=df[["size", "bedrooms", "age"]]
y=df["price"]

model=LinearRegression()
model.fit(x,y)

newhse = pd.DataFrame({
    "size" : [1000],
    "bedrooms" : [3],
    "age" : [4],
})

print("Predicted Price:", model.predict(newhse)[0])