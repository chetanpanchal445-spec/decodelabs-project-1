# PROJECT 1: DATA CLEANING & PREPARATION
# Dataset: E-commerce Orders

# STEP 1: Import Libraries

import pandas as pd
import numpy as np
from pathlib import Path


# STEP 2: Define File Paths

BASE_DIR = Path(__file__).resolve().parent

input_file = BASE_DIR / "Dataset for Data Analytics.xlsx"
output_file = BASE_DIR / "Cleaned_Dataset.xlsx"
report_file = BASE_DIR / "data_quality_report.txt"


# STEP 3: Load Dataset

df = pd.read_excel(input_file)

print("\nDataset Loaded Successfully!")

print("Dataset Shape:", df.shape)

print("\nFirst Five Rows:")
print(df.head())


# STEP 4: Explore Dataset

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe(include="all"))


# STEP 5: Check Missing Values

missing_before = df.isnull().sum()

print("\nMissing Values Before Cleaning:")
print(missing_before)

print("Total Missing Values:",
      df.isnull().sum().sum())


# STEP 6: Handle Missing Values

# Replace missing CouponCode values

df["CouponCode"] = df["CouponCode"].fillna(
    "No Coupon"
)

print("\nMissing Values Handled!")


# STEP 7: Check and Remove Duplicates

duplicates_before = df.duplicated().sum()

print("\nDuplicate Rows:", duplicates_before)

df = df.drop_duplicates()

print("Duplicate Records Removed!")


# STEP 8: Correct Date Format

df["Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce"
)

invalid_dates = df["Date"].isnull().sum()

print("\nInvalid Dates:", invalid_dates)


# STEP 9: Convert Numerical Columns

numeric_columns = [
    "Quantity",
    "UnitPrice",
    "ItemsInCart",
    "TotalPrice"
]

for col in numeric_columns:

    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

print("\nNumerical Data Types Corrected!")


# STEP 10: Clean Text Columns

text_columns = df.select_dtypes(
    include=["object"]
).columns

for col in text_columns:

    df[col] = df[col].str.strip()

print("\nText Cleaning Completed!")


# STEP 11: Identify Invalid Values

invalid_quantity = (df["Quantity"] <= 0).sum()

invalid_unit_price = (df["UnitPrice"] < 0).sum()

invalid_total_price = (df["TotalPrice"] < 0).sum()

print("\nInvalid Quantity:", invalid_quantity)

print("Invalid Unit Price:", invalid_unit_price)

print("Invalid Total Price:", invalid_total_price)


# STEP 12: Validate Total Price

calculated_total = (
    df["Quantity"] * df["UnitPrice"]
)

price_mismatch = ~np.isclose(
    df["TotalPrice"],
    calculated_total,
    atol=0.01
)

mismatch_count = price_mismatch.sum()

print("\nPrice Calculation Mismatches:",
      mismatch_count)


# STEP 13: Final Data Quality Check

missing_after = df.isnull().sum()

duplicates_after = df.duplicated().sum()

print("\nFinal Missing Values:")
print(missing_after)

print("\nFinal Duplicate Rows:",
      duplicates_after)

print("\nFinal Dataset Shape:", df.shape)


# STEP 14: Export Cleaned Dataset

df.to_excel(
    output_file,
    index=False
)

print("\nCleaned Dataset Exported Successfully!")


# STEP 15: Generate Data Quality Report

report = f"""
DATA CLEANING & PREPARATION REPORT
==================================

Original Dataset:
Rows: 1200
Columns: 14

Missing Values Before Cleaning:
{missing_before.to_string()}

Total Missing Values Before:
{missing_before.sum()}

Missing Values After Cleaning:
{missing_after.to_string()}

Total Missing Values After:
{missing_after.sum()}

Duplicate Rows Before:
{duplicates_before}

Duplicate Rows After:
{duplicates_after}

Invalid Dates:
{invalid_dates}

Invalid Quantity:
{invalid_quantity}

Invalid Unit Price:
{invalid_unit_price}

Invalid Total Price:
{invalid_total_price}

Price Calculation Mismatches:
{mismatch_count}

Final Dataset Shape:
{df.shape}

Conclusion:
Dataset cleaning and validation completed.
Cleaned dataset exported successfully.
"""

with open(report_file, "w", encoding="utf-8") as file:
    file.write(report)


# STEP 16: Project Completed

print("\nData Quality Report Generated!")

print("\nPROJECT COMPLETED SUCCESSFULLY!")
