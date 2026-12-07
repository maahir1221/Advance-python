import pandas as pd
import numpy as np

# Load CSV
df = pd.read_csv("Dataset.csv")

print("========== BEFORE CLEANING ==========")
print(df.head())
print()
print(df.isnull().sum())

numeric_cols = [
    "Study_Hours",
    "Attendance_Percentage",
    "Age",
    "Previous_Marks",
    "Final_Marks"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Name"] = df["Name"].fillna("Unknown")

df["Study_Hours"] = df["Study_Hours"].fillna(
    df["Study_Hours"].median()
)

df["Attendance_Percentage"] = df["Attendance_Percentage"].fillna(
    df["Attendance_Percentage"].median()
)

df["Age"] = df["Age"].fillna(
    round(df["Age"].median())
)

df["Previous_Marks"] = df["Previous_Marks"].fillna(
    df["Previous_Marks"].median()
)

df["Residence_Area"] = df["Residence_Area"].replace("", np.nan)
df["Residence_Area"] = df["Residence_Area"].fillna("Unknown")

df["Participation"] = df["Participation"].fillna("No")

df.loc[df["Study_Hours"] < 0, "Study_Hours"] = 0
df.loc[df["Study_Hours"] > 12, "Study_Hours"] = 12

df.loc[df["Attendance_Percentage"] < 0, "Attendance_Percentage"] = 0
df.loc[df["Attendance_Percentage"] > 100, "Attendance_Percentage"] = 100

median_age = round(df["Age"].median())

df.loc[
    (df["Age"] < 10) |
    (df["Age"] > 25),
    "Age"
] = median_age

df["Age"] = df["Age"].astype(int)

df.loc[df["Previous_Marks"] < 0, "Previous_Marks"] = 0
df.loc[df["Previous_Marks"] > 100, "Previous_Marks"] = 100

valid_area = ["Urban", "Rural", "Semi-Urban"]

df.loc[
    ~df["Residence_Area"].isin(valid_area),
    "Residence_Area"
] = "Unknown"

valid_participation = ["Yes", "No"]

df.loc[
    ~df["Participation"].isin(valid_participation),
    "Participation"
] = "No"

df.drop_duplicates(inplace=True)

df.to_csv("student_cleaned_dataset.csv", index=False)

print()
print("========== AFTER CLEANING ==========")
print(df.head())
print()
print(df.isnull().sum())

print("\nCleaning completed successfully!")


from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline


data = pd.read_csv("Dataset.csv")

x=data[["Study_Hours", "Attendance_Percentage"]]
y=data["Result"]