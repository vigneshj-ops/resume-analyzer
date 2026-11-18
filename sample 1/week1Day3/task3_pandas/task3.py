import pandas as pd

df = pd.read_csv("orders.csv")

missing = df["amount"].isna().sum()
duplicates = df.duplicated().sum()

print(f"Missing: amount {missing} | Duplicates: {duplicates}")

df = df.drop_duplicates()

median_amount = df["amount"].median()
df["amount"] = df["amount"].fillna(median_amount)

print(f"Median used: {median_amount:.1f}")

df["amount"] = df["amount"].astype(float)
df["order_id"] = df["order_id"].astype(str)

result = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)
print("\ncustomer_id total orders")
for customer, row in result.iterrows():
    print(f"{customer:<12}{row['total']:<10.0f}{row['orders']}")
