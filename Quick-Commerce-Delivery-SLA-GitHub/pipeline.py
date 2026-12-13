
import pandas as pd
import sqlite3

RAW_FILE = "orders_raw.csv"  # Change the raw filename here only if the input filename changes.

def clean(raw, stores):
    x = raw.drop_duplicates().copy()
    x = x[x["customer_id"] != "test_01"].copy()
    x = x.drop(columns=["city"]).merge(stores[["store_id", "city", "cluster"]], on="store_id", how="left")
    if x[["city", "cluster"]].isna().any().any():
        raise ValueError("Unmatched store_id found.")
    return x

def check(raw, cleaned):
    raw_rows = len(raw)
    duplicates = int(raw.duplicated().sum())
    test_records = int((raw.drop_duplicates()["customer_id"] == "test_01").sum())
    cancelled = int((cleaned["status"] == "cancelled").sum())
    delivered = int((cleaned["status"] == "delivered").sum())
    table = pd.DataFrame({
        "Metric": ["Raw rows", "Exact duplicates removed", "Test records removed", "Rows after cleaning", "Cancelled", "Delivered"],
        "Count": [raw_rows, duplicates, test_records, len(cleaned), cancelled, delivered]
    })
    print(table.to_string(index=False))

def summarize(cleaned):
    x = cleaned[cleaned["status"] == "delivered"].copy()
    x["delivery_minutes"] = pd.to_numeric(x["delivery_minutes"])
    x["on_time"] = x["delivery_minutes"] <= 10
    print("\\nOverall compliance: {:.2f}%".format(100*x["on_time"].mean()))
    print("\\nCompliance by city (%):")
    print((100*x.groupby("city")["on_time"].mean()).round(2).to_string())
    cluster = x.groupby(["city", "cluster"]).agg(
        orders=("order_id", "size"),
        late=("delivery_minutes", lambda s: int((s > 10).sum()))
    )
    cluster["late_rate"] = cluster["late"] / cluster["orders"]
    print("\\nWorst cluster:")
    print(cluster.sort_values("late_rate", ascending=False).head(1).to_string())

def main():
    raw = pd.read_csv(RAW_FILE)
    stores = pd.read_csv("dark_stores.csv")
    cleaned = clean(raw, stores)
    cleaned.to_csv("orders_clean.csv", index=False)
    check(raw, cleaned)
    summarize(cleaned)

if __name__ == "__main__":
    main()
