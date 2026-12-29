import numpy as np
from sklearn.tree import DecisionTreeClassifier

# The true probability of class 1 is high only in the middle.
def probability(x):
    return np.where(np.abs(x) < 0.45, 0.85, 0.15)


rng = np.random.default_rng(42)
grid = np.linspace(-1, 1, 401)
truth = probability(grid)
noise = np.mean(truth * (1 - truth))
samples = []
for _ in range(100):
    x = rng.uniform(-1, 1, 120)
    y = rng.binomial(1, probability(x))
    samples.append((x[:, None], y))

print("Depth    Bias^2   Variance   Expected Brier loss")
for depth in [1, 2, 4, None]:
    predictions = []
    for X, y in samples:
        tree = DecisionTreeClassifier(max_depth=depth, random_state=0)
        tree.fit(X, y)
        p = tree.predict_proba(grid[:, None])[:, 1]
        predictions.append(p)
    values = np.array(predictions)
    bias2 = np.mean((values.mean(axis=0) - truth) ** 2)
    variance = values.var(axis=0).mean()
    loss = bias2 + variance + noise
    label = str(depth) if depth else "Full"
    print(f"{label:5}    {bias2:.4f}   {variance:.4f}     {loss:.4f}")
