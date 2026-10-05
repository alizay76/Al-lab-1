import pandas as pd
from sklearn.linear_model import LinearRegression
data = pd.read_excel("/content/Student_Attendance_Dataset.xlsx")
print(len(data))
c = ["Lab 1", "Lab 2", "Lab 3", "Lab 4", "Lab 5", "Lab 6", "Lab 7", "Lab 8", "Lab 9", "Lab 10"]
data[c] = data[c].replace({"P": 1, "A": 0}).infer_objects(copy=False)
x = data[c]
y = data["Final Marks"]
model = LinearRegression()
model.fit(x, y)
N = [1, 1, 1, 0, 0, 1, 1, 1, 0, 0]
Ndf = pd.DataFrame([N], columns=c)
p = model.predict(Ndf)
print(p)