from collections import Counter, defaultdict
data = [
    (("sunny","hot"),"no"), (("sunny","mild"),"no"),
    (("rainy","mild"),"yes"), (("rainy","cool"),"yes"),
    (("cloudy","mild"),"yes"), (("sunny","cool"),"no"),
    (("cloudy","hot"),"yes"), (("rainy","hot"),"yes")
]
def train(dataset):
    classes = Counter(label for _,label in dataset)
    totals = defaultdict(Counter)
    for features,label in dataset:
        for i,value in enumerate(features):
            totals[label][(i,value)] += 1
    return classes, totals

def predict(features, dataset):
    classes, counts = train(dataset)
    n, k = len(dataset), len(classes)
    scores = {}
    for label, class_count in classes.items():
        score = class_count/n
        for i,value in enumerate(features):
            # Laplace smoothing with three possible values per feature.
            score *= (counts[label][(i,value)]+1)/(class_count+3)
        scores[label] = score
    return max(scores, key=scores.get), scores

if __name__ == "__main__":
    test = ("rainy","cool")
    label, scores = predict(test,data)
    print("Input:",test)
    print("Class scores:",scores)
    print("Predicted class:",label)
