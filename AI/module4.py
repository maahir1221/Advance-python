# ----------1=linear regression---------------

# import pandas as pd
# from sklearn.linear_model import LinearRegression

# # Sample dataset
# data = {
#     "StudyHours": [1, 2, 3, 4, 5, 6],
#     "Marks": [30, 40, 50, 60, 70, 80]
# }

# df = pd.DataFrame(data)

# X = df[["StudyHours"]]
# y = df["Marks"]

# # Create and train model
# model = LinearRegression()
# model.fit(X, y)

# # Predict marks for 7 study hours
# prediction = model.predict(pd.DataFrame({"StudyHours": [7]}))

# print("Predicted Marks:", prediction[0])



# ---------------multileniear regression ---------------------

# import pandas as pd
# from sklearn.linear_model import LinearRegression

# data = {
#     "Size": [500, 700, 900, 1100, 1300, 1500],
#     "Bedrooms": [1, 2, 2, 3, 3, 4],
#     "Age": [10, 8, 6, 5, 3, 2],
#     "Price": [20, 30, 40, 50, 60, 70]
# }

# df = pd.DataFrame(data)

# X = df[["Size", "Bedrooms", "Age"]]
# y = df["Price"]

# model = LinearRegression()
# model.fit(X, y)

# new_house = pd.DataFrame({
#     "Size": [1000],
#     "Bedrooms": [3],
#     "Age": [4]
# })

# print("Predicted Price:", model.predict(new_house)[0])


# -------------------------polynominial regression----------------
#          curve relationship bw 


# import numpy as np
# from sklearn.preprocessing import PolynomialFeatures
# from sklearn.linear_model import LinearRegression

# X = np.array([[1], [2], [3], [4], [5], [6]])
# y = np.array([2, 5, 10, 17, 26, 37])

# # Convert input into polynomial features
# poly = PolynomialFeatures(degree=2)
# X_poly = poly.fit_transform(X)

# model = LinearRegression()
# model.fit(X_poly, y)

# new_data = np.array([[7]])
# new_poly = poly.transform(new_data)

# print("Prediction:", model.predict(new_poly)[0])


# ---------------------classification using logistic regression-------------

# import pandas as pd
# from sklearn.linear_model import LogisticRegression

# data = {
#     "StudyHours": [1, 2, 3, 4, 5, 6, 7, 8],
#     "Result": [0, 0, 0, 0, 1, 1, 1, 1]
# }

# df = pd.DataFrame(data)

# X = df[["StudyHours"]]
# y = df["Result"]

# model = LogisticRegression()
# model.fit(X, y)

# new_student = pd.DataFrame({"StudyHours": [9]})

# prediction = model.predict(new_student)

# if prediction[0] == 1:
#     print("Student will Pass")
# else:
#     print("Student may Fail")


# -----------------------svm-------------------------------

import pandas as pd
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline   #Combines preprocessing and the ML model into one workflow.

data = {
    "StudyHours": [1, 2, 3, 4, 5, 6, 7, 8],
    "Attendance": [40, 45, 55, 60, 75, 80, 90, 95],
    "Result": [0, 0, 0, 0, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

X = df[["StudyHours", "Attendance"]]
y = df["Result"]

model = make_pipeline(
    StandardScaler(),
    SVC(kernel="linear")
)

model.fit(X, y)

student = pd.DataFrame({
    "StudyHours": [6],
    "Attendance": [85]
})

print("Prediction:", model.predict(student)[0])



# ----------------------unsuperwised k-means clustring---------------------

# import pandas as pd
# from sklearn.cluster import KMeans
# import matplotlib.pyplot as plt

# data = {
#     "Income": [20, 22, 25, 60, 65, 70, 100, 110, 120],
#     "Spending": [15, 18, 20, 60, 65, 70, 30, 35, 40]
# }

# df = pd.DataFrame(data)

# model = KMeans(
#     n_clusters=3,
#     random_state=42,   #---not chnage cluster every time 
#     n_init=10          #---- for create 10 centroid 
# )

# df["Cluster"] = model.fit_predict(
#     df[["Income", "Spending"]]
# )

# print(df)

# plt.scatter(
#     df["Income"],
#     df["Spending"],
#     c=df["Cluster"]
# )

# plt.xlabel("Income")
# plt.ylabel("Spending")
# plt.title("Customer Segmentation")
# plt.show()


# -------------------------knn--------------------------

# from sklearn.neighbors import KNeighborsClassifier

# # Training data
# X = [
#     [170, 65],
#     [175, 70],
#     [160, 55],
#     [165, 58]
# ]

# # Labels
# y = ["Football", "Football", "Cricket", "Cricket"]

# # Create model
# model = KNeighborsClassifier(n_neighbors=3)

# # Train model
# model.fit(X, y)

# # New data
# new_person = [[172, 68]]

# # Prediction
# prediction = model.predict(new_person)

# print("Predicted Sport:", prediction[0])


# -----------------------decision tree-------------------

# import pandas as pd
# from sklearn.tree import DecisionTreeClassifier
# import matplotlib.pyplot as plt
# from sklearn.tree import plot_tree

# # Create dataset
# data = {
#     "StudyHours": [1, 2, 3, 4, 5, 6, 7, 8],
#     "Attendance": [40, 45, 55, 60, 75, 80, 90, 95],
#     "Result": [0, 0, 0, 0, 1, 1, 1, 1]
# }

# df = pd.DataFrame(data)

# # Input and output
# X = df[["StudyHours", "Attendance"]]
# y = df["Result"]

# # Create Decision Tree model
# model = DecisionTreeClassifier(random_state=42)

# # Train model
# model.fit(X, y)

# # New student data
# student = pd.DataFrame({
#     "StudyHours": [6],
#     "Attendance": [85]
# })

# # Predict result
# prediction = model.predict(student)[0]

# if prediction == 1:
#     print("Student will PASS")
# else:
#     print("Student will FAIL")



# plt.figure(figsize=(12, 6))

# plot_tree(
#     model,
#     feature_names=["StudyHours", "Attendance"],
#     class_names=["Fail", "Pass"],
#     filled=True
# )

# plt.title("Student Pass/Fail Decision Tree")
# plt.show()
