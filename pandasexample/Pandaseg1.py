import pandas as pd
df=pd.read_csv("pandas_practice_students.csv")
# print(df)
# print(df["name"])
# print(df.loc[9])
# print(df.iloc[20])
# print(df.iloc[0:10])
# print(df[df["passed"]==False])
# print(df[(df["maths"]>=80) & (df["maths"]<=100)])
# df["state"]=["Gujarat", "Arizona", "Arkansas", "Gujarat", "Rajasthan", "Delhi", "Kerala", "California", "Boston", "Sicilia", "Madhya Pradesh", "Uttarakhand", "Beijing", "Pinita", "Shanghai", "Moscow", "Berlin", "Paris", "Monaco", "Albania", "Rome", "Andhra Pradesh", "Bengal", "Maharashtra", "Nagasaki", "Hiroshima", "Italy", "France", "Gujarat", "Bali"]
# print(df)
# df["new_attendence"]=df["attendance_pct"]
# print(df)

# df.loc[24,"maths"]=99
# print(df["maths"])

# df=df.drop(columns=["attendance_pct"])
# print(df)

data={
    "Roll_No":[1, 2],
    "Name":["Maahir", "Arth"]

}


data1= {
    "Roll_No":[1, 2],
    "Marks": [20, 22]
}
df=pd.DataFrame(data)
df1=pd.DataFrame(data1)
result=pd.merge(df,df1,on="Roll_No")
print(result)