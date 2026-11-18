
import pandas as pd

# Read CSV files
customers = pd.read_csv("customers.csv")
orders = pd.read_csv("orders.csv")

# Clean column names
customers.columns = customers.columns.str.strip()
orders.columns = orders.columns.str.strip()

# INNER JOIN
inner_join = pd.merge(
    orders,
    customers,
    on="customer_id",
    how="inner"
)

print("Inner join rows:", len(inner_join), "(customer 104 dropped)")

# LEFT JOIN
left_join = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="left",
    indicator=True
)

no_orders = left_join[left_join["_merge"] == "left_only"]

print("No orders:", ", ".join(no_orders["name"].tolist()))

# OUTER JOIN
outer_join = pd.merge(
    customers,
    orders,
    on="customer_id",
    how="outer",
    indicator=True
)

no_customer = outer_join[outer_join["_merge"] == "right_only"]

for customer_id in no_customer["customer_id"]:
    print("Order without customer: customer_id", customer_id)
