
import pandas as pd

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"

data = pd.read_csv(url)

data.to_csv("iris.csv", index=False)

print("Dataset downloaded successfully!")
print(data.head())
print("Dataset shape:", data.shape)
