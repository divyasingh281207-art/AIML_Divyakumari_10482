try:
    from sklearn.datasets import load_iris
    from sklearn.preprocessing import MinMaxScaler
    iris = load_iris()
    X, y = iris.data, iris.target
    print("Feature names:", iris.feature_names)
    print("Class labels:", iris.target_names)
    print("First 5 labeled records:")
    for row,label in zip(X[:5],y[:5]):
        print(row, "->", iris.target_names[label])
    scaled = MinMaxScaler().fit_transform(X)
    print("Scaled first row:", scaled[0])
except ImportError:
    print("Install dependencies with: pip install scikit-learn")
