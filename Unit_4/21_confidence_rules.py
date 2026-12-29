# Each rule contributes weight times strength of observed evidence.
rules = {
    "High temperature": (0.50, 0.90),
    "Loud fan": (0.30, 0.80),
    "Slow response": (0.20, 0.40)
}


def confidence(evidence):
    weighted_sum = total_weight = 0.0
    for name, (weight, strength) in evidence.items():
        if weight < 0 or not 0 <= strength <= 1:
            raise ValueError("Invalid rule input")
        contribution = weight * strength
        print(f"{name} contributes {contribution:.2f}")
        weighted_sum += contribution
        total_weight += weight
    if not total_weight:
        raise ValueError("At least one positive weight is required")
    return weighted_sum / total_weight


score = confidence(rules)
print(f"Overheating confidence = {score:.0%}")
print("Flag overheating" if score >= 0.70 else "Collect more data")
