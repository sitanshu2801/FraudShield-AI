
import pandas as pd

df = pd.read_csv("data/creditcard.csv")

print("Dataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nColumn Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nTransaction Distribution:")
print(df["Class"].value_counts())
