import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df = pd.read_csv("employee_salary_dataset.csv")

X = df[["Experience_Years"]]
y = df["Monthly_Salary"]

model = LinearRegression()
model.fit(X, y)


prediction = model.predict(pd.DataFrame({
    "Experience_Years": [12]
}))

print("Predicted Salary:", prediction[0])


plt.scatter(X, y, color="blue", label="Employee Data")
plt.plot(X, model.predict(X), color="red", label="Regression Line")

plt.xlabel("Experience Years")
plt.ylabel("Monthly Salary")
plt.title("Experience vs Salary Prediction")
plt.legend()

plt.show()