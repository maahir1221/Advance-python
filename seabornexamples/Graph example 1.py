import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
# data={
#     "Name":["Maahir", "Arth", "Daksh", "Soham", "Priyanshi", "Yukti", "Dhyana", "Parth", "Jenil", "Kishan", "Kishu", "Harshil", "Kiyansh", "Divya", "Manav", "Mahi", "Aditi", "Jhoya", "Diya", "Nirzara"],
#     "Age":[18, 17, 18, 18, 19, 18, 17, 15, 19, 20, 16, 21, 8, 13, 18, 18, 17, 17, 18, 20]
# }
#
# df=pd.DataFrame(data)
#
# sns.barplot(x="Name", y="Age", data=df)
# plt.title("Age")
# plt.show()

# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt

data= {
    'Over': [1,2,3,4,5,6,7,8,9,10, 1,2,3,4,5,6,7,8,9,10],
    'Runs': [12,10,9,10,6,9,8,6,5,16, 10,9,7,8,12,10,11,18,6,10],
    'Team': ['India','India','India','India','India','India','India','India','India','India',
             'Australia','Australia','Australia','Australia','Australia','Australia','Australia','Australia','Australia','Australia']
}

df = pd.DataFrame(data)
sns.lineplot(data=df, x='Over', y='Runs', hue='Team', marker='o')
plt.show()