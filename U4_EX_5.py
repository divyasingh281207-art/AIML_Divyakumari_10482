# Naive probabilistic risk categories using attendance and internal marks.
def predict(attendance, internal):
    if attendance >= 75 and internal >= 40:
        return "High chance of passing"
    if attendance < 60 or internal < 25:
        return "At risk of failing"
    return "Moderate chance of passing"

students = [
    ("Asha",88,42), ("Rohan",52,21), ("Meera",70,33), ("Dev",91,46)
]
for name, attendance, internal in students:
    print(f"{name}: attendance={attendance}%, internal={internal}/50 -> {predict(attendance,internal)}")
