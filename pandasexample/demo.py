# import pandas as pd
# data={
#     "name":["meshwa","heer","zalak","yashvi"],
#     "salary":[12,34,56,67],

# }
# data1=pd.DataFrame(data)
# print(data1)
# print(data1["name"])
# print(data1["salary"])
# print(data1.tail())



# data = pd.read_csv(r'D:\Python\Book1.csv')
# print(data)

# import pandas as pd

# data = [1,2,3,4,5]
# a = pd.Series(data)
# print(a)

import pandas as pd

# data ={
#     "name":["ram","shyam","random"],
#     "age":[20,30,40]
# }
# a = pd.DataFrame(data)
# print(a)
# a.to_csv("demo.csv")
# print(a.describe())
# # print(a.head(2))
# print(a.tail(2))
# import pandas as pd

# data = pd.read_csv(r"D:\Python\Book1.csv")
# print(data)


# import pandas as pd
# a=pd.read_csv("demo.csv")
# data=pd.DataFrame(a)
# print(data)

import pandas as pd

data={
    "name":["meshwa","heer","zalak"],
    "marks":[89,78,90],
    "city":["ahm","surat","jam"]
}
df=pd.DataFrame(data)
# print(df.loc[1])
# print("--------------")
# print(df.iloc[0])
# print(df.iloc[0:2])
#
# print(df[(df["marks"]>=80) & (df["marks"]<=100)])

df["country"]=["india","usa","canada"]
print(df)

df["bsmarks"]=df["marks"]+5
print(df)

df.loc[0,"marks"]=99
print(df)

df=df.drop(columns=["marks"])
print(df)


import pandas as pd
data={
    "name":[" meshwa ","heer","zalak",None],
    "age":[12,34,None,56],
    "city":["ahme","surat",None,"bhav"],
    "salary":[50,78,56,None]
}
df=pd.DataFrame(data)
print(df.isnull().sum())
# print(df.drop_duplicates())
df["name"]=df["name"].fillna("unknown")
df["city"]=df["city"].fillna("unknown")
df["age"]=df["age"].fillna(df["age"].mean())
print(df)