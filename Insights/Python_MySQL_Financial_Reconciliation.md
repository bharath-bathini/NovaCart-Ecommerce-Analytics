# NovaCart Python–MySQL Financial Reconciliation

## Objective
Verify that Python's cleaned order dataset and the MySQL export contain the same orders and financial values.

## Source files inspected
- Python source of truth: `Data/processed/orders_cleaned.csv`
- Complete MySQL export supplied for verification: `mysql_orders_reconciled(2).csv`
- Earlier partial export: `mysql_orders_financial_check.csv`
- Earlier source-check export: `mysql_orders_source_check(1).csv`

## Order coverage findings
| Export | Rows | Unique order IDs | Finding |
|---|---:|---:|---|
| Python cleaned orders | 50,000 | 50,000 | Complete |
| Earlier MySQL financial check | 45,868 | 45,868 | Partial; omitted 4,132 orders |
| MySQL source check | 10,000 | 10,000 | Partial; first 10,000 orders only |
| Reconciled MySQL export | 50,000 | 50,000 | Complete |

The earlier mismatch was caused by comparing Python's 50,000-row dataset with a 45,868-row MySQL export. The 10,000-row source-check file was also a partial export.

## Financial comparison
The complete 50,000-row MySQL reconciled export matches `Data/processed/orders_cleaned.csv` exactly for every order and each of the five financial columns.

| Metric | Python total | MySQL total | Difference |
|---|---:|---:|---:|
| Gross sales | ₹5,645,874,630.36 | ₹5,645,874,630.36 | ₹0.00 |
| Discount amount | ₹845,514,085.77 | ₹845,514,085.77 | ₹0.00 |
| Net revenue | ₹4,800,360,544.59 | ₹4,800,360,544.59 | ₹0.00 |
| Product cost | ₹4,187,946,350.20 | ₹4,187,946,350.20 | ₹0.00 |
| Profit | ₹598,903,173.30 | ₹598,903,173.30 | ₹0.00 |

## Additional Feature-Engineered Dataset Verification

The feature-engineered dataset, `Data/feature_engineered/orders_features.csv`, was separately compared against the cleaned source dataset, `Data/processed/orders_cleaned.csv`.

Both datasets contain 50,000 orders with 50,000 unique order IDs. The comparison found no missing order IDs and no mismatches in the financial values checked.

### Verification results

| Validation | Result |
|---|---:|
| Cleaned dataset rows | 50,000 |
| Feature-engineered dataset rows | 50,000 |
| Unique order IDs in both datasets | 50,000 |
| Missing order IDs | 0 |
| Financial mismatches | 0 |
| Other checked field mismatches | 0 |

### Financial comparison

| Metric | Cleaned dataset | Feature-engineered dataset | Difference |
|---|---:|---:|---:|
| Gross Sales | ₹5,645,874,630.36 | ₹5,645,874,630.36 | ₹0.00 |
| Discount Amount | ₹845,514,085.77 | ₹845,514,085.77 | ₹0.00 |
| Net Revenue | ₹4,800,360,544.59 | ₹4,800,360,544.59 | ₹0.00 |
| Product Cost | ₹4,187,946,350.20 | ₹4,187,946,350.20 | ₹0.00 |
| Shipping Cost | ₹13,511,021.09 | ₹13,511,021.09 | ₹0.00 |
| Profit | ₹598,903,173.30 | ₹598,903,173.30 | ₹0.00 |

Profit margin was also checked and found to be consistent. No meaningful financial discrepancies were identified.

**Conclusion:** The feature-engineered dataset is synchronized with the cleaned dataset. No refresh or correction is required based on this verification.

## Final Reconciliation Conclusion

The complete MySQL export matches the Python cleaned dataset for the five financial columns compared in the original Python–MySQL reconciliation.

The feature-engineered dataset has also been independently verified against the cleaned dataset. Both contain the same 50,000 orders, and all six financial totals shown above match exactly.

The earlier feature-engineered discrepancy is not present in the files used for this latest verification. No financial dataset correction is currently required.

## Reproducibility
Use the corrected `compare_python_mysql.py` included with this fix. Place the complete MySQL export at `Data/analysis_outputs/mysql_orders_reconciled.csv`, or pass its path using `--mysql`. The script checks duplicate IDs, coverage, row-level differences, and writes detailed and summary CSV reports.
