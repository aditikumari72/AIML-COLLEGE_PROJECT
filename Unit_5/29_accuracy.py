# Rows are actual labels and columns are predicted labels.
def accuracy(tp, tn, fp, fn):
    if min(tp, tn, fp, fn) < 0:
        raise ValueError("Counts must be nonnegative")
    total = tp + tn + fp + fn
    if total == 0:
        raise ValueError("No examples to evaluate")
    return (tp + tn) / total


tp, tn, fp, fn = 42, 38, 8, 12
print("                 Predicted +    Predicted -")
print(f"Actual +          {tp:5}          {fn:5}")
print(f"Actual -          {fp:5}          {tn:5}")
print(f"Accuracy = {accuracy(tp, tn, fp, fn):.2%}")
