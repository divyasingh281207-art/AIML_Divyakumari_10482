rules = [
    ("fever and cough", 0.75),
    ("fever and body ache", 0.65),
    ("cough and fatigue", 0.55),
]
def combine_confidence(values):
    # Noisy-OR style combination for independent supporting rules.
    remaining = 1.0
    for confidence in values:
        remaining *= (1-confidence)
    return 1-remaining

if __name__ == "__main__":
    for rule, confidence in rules:
        print(f"Rule: {rule:22s} confidence = {confidence:.2f}")
    result = combine_confidence([c for _,c in rules])
    print(f"Combined confidence = {result:.3f} ({result*100:.1f}%)")
