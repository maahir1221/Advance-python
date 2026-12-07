#mean

# import numpy as np

# marks = [60, 70, 80, 90, 100]

# mean = np.mean(marks)

# print("Mean:", mean)



#--------------------------------median----------------------

# import numpy as np

# data = [10, 20, 30, 40, 50]

# print("Median:", np.median(data))

# ----------------------------mode----------------------

# from statistics import mode

# data = [10, 20, 20, 30, 40, 20, 50]

# print("Mode:", mode(data))

# -----------------------range-------------------------
# data = [10, 20, 30, 40, 50]

# result = max(data) - min(data)

# print("Range:", result)


# ------------corelation------------------
# import numpy as np

# hours = [1, 2, 3, 4, 5]
# marks = [30, 40, 50, 60, 70]

# result = np.corrcoef(hours, marks)

# print(result)


# --------------linear algebra ----------------
#--scaler---

# scalar = 10

# print("Scalar:", scalar)
# print("Multiply:", scalar * 5)
# print("Addition:", scalar + 20)


# -----------------vector----------------
# import numpy as np

# vector = np.array([10, 20, 30])

# print("Vector:", vector)
# print("First value:", vector[0])
# print("Second value:", vector[1])


# -------------------matrix----------------
# import numpy as np

# matrix = np.array([
#     [1, 2],
#     [3, 4]
# ])

# print(matrix)

# print("Rows:", matrix.shape[0])
# print("Columns:", matrix.shape[1])

# ------------matrix addition-------------------
# import numpy as np

# A = np.array([[1, 2], [3, 4]])

# B = np.array([[5, 6], [7, 8]])

# result = A + B

# print(result)

# ------sclar multi--------------------
# import numpy as np

# A = np.array([
#     [1, 2],
#     [3, 4]
# ])

# result = 2 * A

# print(result)


# ------------matrix mult-----------------

# import numpy as np

# A = np.array([
#     [1, 2],
#     [3, 4]
# ])

# B = np.array([
#     [5, 6],
#     [7, 8]
# ])

# result = np.dot(A, B)

# print(result)