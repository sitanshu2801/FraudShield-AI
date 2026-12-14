
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data" / "PS_20174392719_1491204439457_log.csv"
)

print("Dataset Shape:")
print(df.shape)

print("\nFraud Distribution:")
print(df["isFraud"].value_counts())

print("\nFraud Percentage:")
print(df["isFraud"].value_counts(normalize=True) * 100)

print("\nFraud Count by Transaction Type:")
print(
    df.groupby("type")["isFraud"].sum().sort_values(ascending=False)
)

print("\nTransaction Types and Fraud Counts:")
print(pd.crosstab(df["type"], df["isFraud"]))
