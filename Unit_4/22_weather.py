# Illustrative probabilities for rain and dry weather.
prior = {"Rain": 0.4, "Dry": 0.6}
p_high_humidity = {"Rain": 0.8, "Dry": 0.3}
p_cool = {"Rain": 0.7, "Dry": 0.4}


def predict(humidity, temperature):
    scores = {}
    for weather in prior:
        h = p_high_humidity[weather]
        t = p_cool[weather]
        # Assume independent readings given the weather class.
        humidity_likelihood = h if humidity >= 70 else 1 - h
        temp_likelihood = t if temperature < 25 else 1 - t
        scores[weather] = prior[weather] * humidity_likelihood * temp_likelihood
    total = sum(scores.values())
    return {k: v / total for k, v in scores.items()}


for humidity, temp in [(85, 22), (45, 31)]:
    p = predict(humidity, temp)
    print(f"{humidity}% RH, {temp} C -> {max(p, key=p.get)}")
    print(f"Rain = {p['Rain']:.2%}, Dry = {p['Dry']:.2%}")
