import pandas as pd

df = pd.read_csv("../data/sales_data.csv")

#Step 1



assert (df["price"] >= 0).all(), "Found negative prices"

print(df)