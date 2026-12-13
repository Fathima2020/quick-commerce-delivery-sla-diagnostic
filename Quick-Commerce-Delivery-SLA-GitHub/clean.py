
import pandas as pd

raw = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")

raw_rows = len(raw)
duplicates_removed = int(raw.duplicated().sum())
orders = raw.drop_duplicates().copy()

test_records_removed = int((orders["customer_id"] == "test_01").sum())
orders = orders[orders["customer_id"] != "test_01"].copy()

orders = orders.drop(columns=["city"])
orders = orders.merge(stores[["store_id", "city", "cluster"]], on="store_id", how="left")

if orders["city"].isna().any() or orders["cluster"].isna().any():
    raise ValueError("Some orders do not match a store in dark_stores.csv")

orders.to_csv("orders_clean.csv", index=False)

clean_rows = len(orders)
cancelled = int((orders["status"] == "cancelled").sum())
delivered = int((orders["status"] == "delivered").sum())

reconciliation = pd.DataFrame({
    "Metric": ["Raw rows", "Exact duplicates removed", "Test records removed",
               "Rows after cleaning", "Cancelled", "Delivered"],
    "Count": [raw_rows, duplicates_removed, test_records_removed,
              clean_rows, cancelled, delivered]
})
print(reconciliation.to_string(index=False))
