import pandas as pd
import urllib.request
import os

# Download dataset if it is not present
file_name = "Titanic-Dataset.csv"
url = "https://raw.githubusercontent.com/kaggle-crew/titanic/master/data/train.csv"

if not os.path.exists(file_name):
    print("Downloading dataset...")
    urllib.request.urlretrieve(url, file_name)

# Read CSV file
data = pd.read_csv(file_name)

# Show first five rows
print("First five rows:")
print(data.head())

# Show last five rows
print("\nLast five rows:")
print(data.tail())

# Show rows and columns
print("\nShape of dataset:")
print(data.shape)

# Show column names
print("\nColumns:")
print(data.columns)

# Target column
target = "Survived"

# Features used as input
features = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]

print("\nPrediction target:")
print(target)

print("\nInput features:")
print(features)

# Check empty values
print("\nMissing values:")
print(data.isnull().sum())

print("\nLab 9 task completed.")