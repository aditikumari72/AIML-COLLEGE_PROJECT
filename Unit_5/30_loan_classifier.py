# Synthetic data only. Columns are score, debt ratio (%) and label.
# A label of 1 means approved in this classroom example.
records = [(750, 20, 1), (720, 30, 1), (700, 35, 1),
           (730, 25, 0), (680, 28, 1), (780, 45, 1),
           (610, 40, 0), (670, 25, 0)]


def approve(score, debt):
    return int(score >= 700 and debt <= 35)


def ratio(a, b):
    return a / b if b else 0.0


actual = [y for _, _, y in records]
pred = [approve(s, d) for s, d, _ in records]
pairs = list(zip(actual, pred))
tp, tn = pairs.count((1, 1)), pairs.count((0, 0))
fp, fn = pairs.count((0, 1)), pairs.count((1, 0))
precision = ratio(tp, tp + fp)
recall = ratio(tp, tp + fn)
f1 = ratio(2 * precision * recall, precision + recall)

print("Predictions =", pred)
print(f"TP = {tp}, TN = {tn}, FP = {fp}, FN = {fn}")
print(f"Precision = {precision:.2%}")
print(f"Recall = {recall:.2%}")
print(f"F1-score = {f1:.2%}")
