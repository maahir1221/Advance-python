import pandas as pd
from sklearn.linear_model import LogisticRegression

data = {
    "stdhrs" : [1, 2, 3, 4, 5, 6, 7, 8],
    "result" : [0, 0, 0, 0, 1, 1, 1, 1]
}

df=pd.DataFrame(data)

x=df[["stdhrs"]]
y=df["result"]

model = LogisticRegression()
model.fit(x,y)

newstd=pd.DataFrame({"stdhrs" : [9]})

prediction = model.predict(newstd)

if prediction[0] == 1:
    print("Student will Pass")
else:
    print("Student may Fail")