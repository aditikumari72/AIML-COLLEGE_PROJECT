# A sensor tests manufactured parts for defects.
def bayes(prior, sensitivity, false_alarm):
    if not all(0 <= p <= 1 for p in (prior, sensitivity, false_alarm)):
        raise ValueError("Each probability must be between 0 and 1")
    true_positive = prior * sensitivity
    false_positive = (1 - prior) * false_alarm
    positive = true_positive + false_positive
    if positive == 0:
        raise ValueError("Conditioning event has probability zero")
    return positive, true_positive / positive


prior = 0.02
sensitivity = 0.95
false_alarm = 0.05
evidence, posterior = bayes(prior, sensitivity, false_alarm)
print(f"P(defect) = {prior:.2%}")
print(f"P(+ | defect) = {sensitivity:.2%}")
print(f"P(+ | good) = {false_alarm:.2%}")
print(f"P(+) = {evidence:.2%}")
print(f"P(defect | +) = {posterior:.2%}")
