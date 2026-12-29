# Example rule using attendance (%) and internal marks out of 30.
def predict(attendance, internal):
    if not (0 <= attendance <= 100 and 0 <= internal <= 30):
        raise ValueError("Invalid attendance or marks")
    if attendance >= 75 and internal >= 12:
        return "Likely pass"
    return "At risk"


records = [
    ("Asha", 88, 24),
    ("Aman", 70, 26),
    ("Sara", 90, 10),
    ("Dev", 75, 12)
]
for name, attendance, internal in records:
    outcome = predict(attendance, internal)
    print(f"{name:5} {attendance}%  {internal}/30  {outcome}")
