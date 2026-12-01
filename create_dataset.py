
from sklearn.datasets import load_iris
import pandas as pd

iris = load_iris(as_frame=True)

data = iris.frame

data.to_csv("iris.csv", index=False)

print("Iris dataset created successfully!")
print(data.head())
print("Dataset shape:", data.shape)
