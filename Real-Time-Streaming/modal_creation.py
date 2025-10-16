from sklearn.linear_model import LinearRegression
import joblib
import numpy as np

X = np.random.rand(100, 2) * 100
y = 0.5 * X[:, 0] + 0.3 * X[:, 1] + np.random.randn(100) * 5

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, 'model.pkl')
print("Model trained and saved as model.pkl")
