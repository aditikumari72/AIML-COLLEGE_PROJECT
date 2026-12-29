import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler

marks = np.array([40, 50, 60, 70, 80], dtype=float).reshape(-1, 1)
scaled = MinMaxScaler().fit_transform(marks)
standard = StandardScaler().fit_transform(marks)

print("Marks   Min-max    Z-score")
for x, m, z in zip(marks[:, 0], scaled[:, 0], standard[:, 0]):
    print(f"{x:5.0f}   {m:7.2f}   {z:8.3f}")
print(f"Z-score mean = {standard.mean():.2f}")
print(f"Z-score standard deviation = {standard.std():.2f}")
