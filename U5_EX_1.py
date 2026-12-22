# Rule-based educational example; not suitable for real lending decisions.
def approve(income, credit_score, debt_ratio):
    if income >= 30000 and credit_score >= 700 and debt_ratio <= 0.40:
        return "Approved"
    return "Not approved"

applicants = [(45000,740,0.25),(22000,650,0.35),(50000,680,0.50)]
for i,(income,score,debt) in enumerate(applicants,1):
    print(f"Applicant {i}: {approve(income,score,debt)}")
