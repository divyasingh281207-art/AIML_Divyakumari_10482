def bayes(prior, sensitivity, false_positive):
    # P(D|+) = P(+|D)P(D) / P(+)
    numerator = sensitivity * prior
    positive_probability = numerator + false_positive * (1 - prior)
    posterior = numerator / positive_probability
    print(f"P(D) = {prior:.3f}")
    print(f"P(+|D) = {sensitivity:.3f}")
    print(f"P(+|not D) = {false_positive:.3f}")
    print(f"P(D|+) = {posterior:.3f} ({posterior*100:.2f}%)")

if __name__ == "__main__":
    bayes(prior=0.01, sensitivity=0.95, false_positive=0.05)
