
import numpy as np
import pandas as pd

# Load real CSV dataset
data = pd.read_csv("iris.csv")

print("First 5 rows:")
print(data.head())

# Select numerical columns
numeric_data = data.select_dtypes(include=np.number)

# Convert to NumPy array
arr = numeric_data.to_numpy()

# Calculate mean
mean_values = np.mean(arr, axis=0)

# Calculate standard deviation
std_values = np.std(arr, axis=0)

# Calculate correlation
correlation = np.corrcoef(arr, rowvar=False)

print("\nMean:")
print(mean_values)

print("\nStandard Deviation:")
print(std_values)

print("\nCorrelation Matrix:")
print(correlation)

# Display column names
print("\nColumns:")
print(numeric_data.columns.tolist())
# Dataset information
print("\nDataset Information:")
print("Number of rows:", data.shape[0])
print("Number of columns:", data.shape[1])

print("\nMissing Values:")
print(data.isnull().sum())