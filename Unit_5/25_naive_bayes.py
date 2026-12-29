import numpy as np
from sklearn.naive_bayes import BernoulliNB

# Features indicate whether "free" and "win" occur in a message.
X = np.array([[1, 1], [1, 1], [1, 0], [0, 1],
              [0, 0], [0, 0], [1, 0], [0, 1]])
y = np.array(["spam"] * 4 + ["normal"] * 4)

model = BernoulliNB(alpha=1.0)  # Laplace smoothing
model.fit(X, y)
sample = np.array([[1, 1]])
probs = model.predict_proba(sample)[0]
for label, p in zip(model.classes_, probs):
    print(f"P({label} | free, win) = {p:.2%}")
print("Prediction =", model.predict(sample)[0])
