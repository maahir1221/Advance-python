
import seaborn as sns
import matplotlib.pyplot as plt

m=["jan","feb","mar","apr","may","jun","jul"]
sales=[300,300,99,38,57,67,56]

sns.histplot(sales,bins=20)
plt.title("Sales by month")
plt.show()
