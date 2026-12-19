
import pandas as pd

orders = pd.read_csv(
    "Data/feature_engineered/orders_features.csv"
)

returns = pd.read_csv(
    "Data/feature_engineered/returns_features.csv"
)

print("=" * 60)
print("DAY 6 - BUSINESS LOGIC VERIFICATION")
print("=" * 60)

# 1. Order status distribution
print("\n1. ORDER STATUS DISTRIBUTION")
print(orders["order_status"].value_counts())

# 2. Financial totals by order status
print("\n2. FINANCIAL RESULTS BY ORDER STATUS")

status_analysis = orders.groupby("order_status").agg(
    Orders=("order_id", "count"),
    Revenue=("net_revenue", "sum"),
    Profit=("profit", "sum")
)

print(status_analysis)

# 3. Check duplicate return records
print("\n3. RETURN RECORD VALIDATION")
print("Return records:", len(returns))
print("Unique returned order IDs:", returns["order_id"].nunique())
print("Duplicate return order IDs:",
      returns["order_id"].duplicated().sum())

# 4. Compare return flags
print("\n4. RETURN FLAG VALIDATION")

returned_ids = set(returns["order_id"])

orders["return_flag_from_returns"] = (
    orders["order_id"].isin(returned_ids)
)

print(pd.crosstab(
    orders["is_returned"],
    orders["return_flag_from_returns"]
))

# 5. Check cancelled and returned orders
print("\n5. CANCELLED AND RETURNED ORDER CHECK")

cancelled = orders["order_status"].eq("Cancelled")
returned = orders["return_flag_from_returns"]

print("Cancelled orders:", cancelled.sum())
print("Returned orders:", returned.sum())
print("Both cancelled and returned:", (cancelled & returned).sum())

# 6. Check unmatched return IDs
print("\n6. UNMATCHED RETURN RECORDS")

unmatched = returns[
    ~returns["order_id"].isin(orders["order_id"])
]

print("Unmatched return records:", len(unmatched))

print("\nVERIFICATION COMPLETED")
