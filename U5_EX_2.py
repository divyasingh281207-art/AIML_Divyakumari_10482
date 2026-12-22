# Demonstrate model complexity using polynomial degree on noisy sample data.
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_squared_error

rng = np.random.default_rng(7)
X = np.linspace(0,1,40).reshape(-1,1)
y = np.sin(2*np.pi*X[:,0]) + rng.normal(0,0.20,40)
X_test = np.linspace(0,1,200).reshape(-1,1)
y_test = np.sin(2*np.pi*X_test[:,0])
for degree in [1,3,12]:
    model = make_pipeline(PolynomialFeatures(degree),LinearRegression())
    model.fit(X,y)
    train_error = mean_squared_error(y,model.predict(X))
    test_error = mean_squared_error(y_test,model.predict(X_test))
    print(f"Degree {degree:2d}: train MSE={train_error:.4f}, test MSE={test_error:.4f}")
print("Low degree may underfit; very high degree may overfit.")
