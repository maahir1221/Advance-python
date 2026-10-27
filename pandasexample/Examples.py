import numpy as np
import pandas as pd
ser=pd.Series()
print(ser)
data=np.array(['g', 'e','e', 'k', 's'])
ser=pd.Series(data)
print(ser)

# df=pd.DataFrame()
# print(df)
# Ist=['Geeks', 'For', 'Geeks', 'is', 'portal', 'for', 'Geeks']
# df=pd.DataFrame(Ist)
# print(df)

# data={
#     'Name':("Maahir", "Arth", "Daksh", "Aditya"),
#     'Height':(5.1, 6.2, 5.1, 5.2),
#     'Qualification':("B.Tech", "CA", "B.BA", "B.Tech")
# }
# df=pd.DataFrame(data)
# # print(df)
#
# address=["Ahmedabad", 'Bangalore', 'Chennai', 'Patna']
# df['Address']=address
# print(df)
#
# df.to_csv("Details.csv")

# data=pd.date_range('1/1/2008', periods = 10, freq = 'h')
# print(data)
# data=pd.date_range('1/1/2008', periods = 10, freq = 'h')
# x=pd.to_datetime(6).now()
# x.month, x.year
# t=pd.tslib.Timestamp.now()
# print(t)