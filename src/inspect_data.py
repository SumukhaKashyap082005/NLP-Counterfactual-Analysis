import pandas as pd


df = pd.read_csv("../data/counterfactual_fairness_dataset_expanded.csv")

print("Total rows:", len(df))
print("\nColumn names:")
for col in df.columns:
    print("-", col)

print("\nSample rows:")
print(df.head(2))

print("\nData types:")
print(df.dtypes)
