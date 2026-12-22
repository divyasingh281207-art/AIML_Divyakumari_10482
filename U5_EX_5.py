# Educational rule-based triage example, not a medical diagnosis.
def assess(fever, cough, fatigue, covid_test=None, blood_report=None):
    score = sum([fever,cough,fatigue])
    if covid_test == "positive":
        return "Positive test: seek guidance from a qualified healthcare professional."
    if score == 3:
        return "Symptoms are consistent with possible viral infection; testing/clinical review advised."
    if score == 2:
        return "Some symptoms present; monitor and seek clinical advice if worsening."
    return "Insufficient symptom evidence in this simple rule set."

print(assess(fever=True,cough=True,fatigue=True,
             covid_test="not available",blood_report="pending"))
