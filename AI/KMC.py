import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

data = {
    "income": [20, 22, 25, 60, 65, 70, 100, 110, 120],
    "spending": [15, 18, 20, 60, 65, 70, 30, 35, 40]
}

df = pd.DataFrame(data)

x = df[["income"]]