import matplotlib.pyplot as plt

# m=["jan","feb","mar","apr","may"]
# sales=[100,200,300,400,500]
#
# plt.plot(m,sales,marker="o",label="sales")
# plt.title("sales plot")
# plt.xlabel("sales")
# plt.ylabel("sales")
# plt.show()

# m=["jan","feb","mar","apr","may"]
# sales=[100,200,300,400,500]

# plt.bar(m,sales)
# plt.title("sales plot")
# plt.xlabel("sales")
# plt.ylabel("sales")
# plt.show()


# m=["jan","feb","mar","apr","may"]
# sales=[100,100,200,300,300]

# plt.hist(sales,bins=5)
# plt.title("sales plot")
# plt.xlabel("sales")
# plt.ylabel("sales")
# plt.show()

# m=["jan","feb","mar","apr","may"]
# sales=[100,200,300,400,500]
# size=[3,5,100,50,40]

# plt.scatter(m,sales,s=size,c="red")
# plt.title("sales plot")
# plt.xlabel("sales")
# plt.ylabel("sales")
# plt.show()

m=[40,50,55,60,65,70,75,80,95,100]

plt.boxplot(m)
plt.show()