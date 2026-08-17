# Transaction Data Cleaning Pipeline

A data cleaning pipeline built with pandas that takes a raw, messy transactions CSV and produces a validated, cleaned dataset ready for analysis.

## What It Does

Raw transaction exports often contain bad data — malformed dates, non-numeric or negative prices, and invalid quantities. This pipeline detects and removes those rows so downstream analysis isn't skewed by garbage data.

## Pipeline

1. **Raw data** — load `transactions.csv` into a pandas DataFrame and drop rows with missing values
2. **Validation** — check each row's date against a `YYYY-MM-DD` / `YYYY/MM/DD` pattern (with valid month/day ranges) using regex, and validate that price is a positive number and quantity is a non-negative integer
3. **Cleaning** — drop any row that fails validation
4. **Export** — write the cleaned data to `transactions_cleaned.csv` and print a before/after summary (rows before, rows after, rows removed)

## Tech Stack

- pandas
- `re` (regex)
- `datetime`

## How to Run

```
python transaction_data_cleaning.py
```

Make sure `transactions.csv` is in the same directory as the script. The cleaned output is written to `transactions_cleaned.csv`.
