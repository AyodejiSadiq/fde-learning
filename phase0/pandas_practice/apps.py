import pandas as pd

df = pd.read_csv("applications.csv")
print(df)

print(df[df["salary"] >= 100000])

print(df.sort_values("salary", ascending=False))
print(df.groupby("status")["salary"].mean())

