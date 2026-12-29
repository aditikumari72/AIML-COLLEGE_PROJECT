# Fictional jurisdiction for a rule-based reasoning exercise.
# Flags indicate that the other requirements have been met.
def eligible(age, citizen, registered, licensed, work_permit):
    if age < 0:
        raise ValueError("Age must be nonnegative")
    return {
        "vote": age >= 18 and citizen and registered,
        "drive": age >= 18 and licensed,
        "work": age >= 16 and work_permit
    }


# Each record gives age, citizenship, registration, licence, permit.
people = {
    "Asha": (17, True, False, False, True),
    "Ravi": (18, True, True, False, True),
    "Neha": (22, False, False, True, True)
}
for name, record in people.items():
    allowed = eligible(*record)
    print(name, [task for task, ok in allowed.items() if ok])
