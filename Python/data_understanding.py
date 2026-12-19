import os
import pandas as pd

# ============================================================
# NOVACART - DATA UNDERSTANDING
# Purpose: Understand the structure and characteristics
# of the raw e-commerce datasets before cleaning.
# ============================================================

# STEP 1: DEFINE DATA PATHS

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(PROJECT_DIR, "Data", "raw")

dataset_files = {
    "Customers": "customers.csv",
    "Products": "products.csv",
    "Orders": "orders.csv",
    "Returns": "returns.csv"
}

datasets = {}

# STEP 2: LOAD DATASETS

print("=" * 65)
print("NOVACART - DATA UNDERSTANDING")
print("=" * 65)

for dataset_name, filename in dataset_files.items():
    file_path = os.path.join(RAW_DATA_DIR, filename)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    datasets[dataset_name] = pd.read_csv(file_path)

    print(f"\n{dataset_name} dataset loaded successfully.")
    print(f"Rows: {datasets[dataset_name].shape[0]:,}")
    print(f"Columns: {datasets[dataset_name].shape[1]:,}")


# STEP 3: INSPECT COLUMN NAMES AND DATA TYPES

for dataset_name, df in datasets.items():
    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} - COLUMNS AND DATA TYPES")
    print("=" * 65)

    print(df.dtypes)


# STEP 4: DISPLAY SAMPLE RECORDS

for dataset_name, df in datasets.items():
    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} - FIRST FIVE RECORDS")
    print("=" * 65)

    print(df.head())


# STEP 5: REVIEW MISSING VALUES

for dataset_name, df in datasets.items():
    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} - MISSING VALUE SUMMARY")
    print("=" * 65)

    missing_summary = df.isnull().sum()

    print(missing_summary)
    print(f"Total missing values: {missing_summary.sum():,}")


# STEP 6: REVIEW DUPLICATE ROWS

for dataset_name, df in datasets.items():
    duplicate_count = df.duplicated().sum()

    print(
        f"\n{dataset_name} dataset duplicate rows: "
        f"{duplicate_count:,}"
    )


# STEP 7: SUMMARIZE NUMERICAL COLUMNS

for dataset_name, df in datasets.items():
    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} - NUMERICAL SUMMARY")
    print("=" * 65)

    numerical_columns = df.select_dtypes(include="number")

    if not numerical_columns.empty:
        print(numerical_columns.describe())
    else:
        print("No numerical columns found.")


# STEP 8: SUMMARIZE CATEGORICAL COLUMNS

for dataset_name, df in datasets.items():
    print("\n" + "=" * 65)
    print(f"{dataset_name.upper()} - CATEGORICAL SUMMARY")
    print("=" * 65)

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    )

    if not categorical_columns.empty:
        print(categorical_columns.describe())
    else:
        print("No categorical columns found.")


# STEP 9: FINAL SUMMARY

print("\n" + "=" * 65)
print("DATA UNDERSTANDING SUMMARY")
print("=" * 65)

for dataset_name, df in datasets.items():
    print(
        f"{dataset_name}: "
        f"{df.shape[0]:,} rows, "
        f"{df.shape[1]:,} columns"
    )

print("\nData understanding completed successfully.")
