# IF every symptom in a rule is present, THEN suggest its fault.
rules = [
    ({"no_lights", "no_response"}, "Power supply issue"),
    ({"paper_stuck", "error_light"}, "Paper jam"),
    ({"faded_print", "low_ink"}, "Ink cartridge nearly empty"),
    ({"online", "jobs_waiting"}, "Print queue stalled")
]


def diagnose(symptoms):
    matches = []
    for conditions, fault in rules:
        if conditions <= symptoms:
            matches.append(fault)
    return matches or ["Insufficient evidence"]


cases = [
    {"paper_stuck", "error_light"},
    {"faded_print", "low_ink", "online", "jobs_waiting"},
    {"error_light"}
]
for i, case in enumerate(cases, 1):
    print("Case", i, "=", ", ".join(diagnose(case)))
