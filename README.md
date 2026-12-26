# Project 1: Data Cleaning & Preparation

## About the Project

This project focuses on cleaning and preparing a raw E-commerce Orders dataset using Python and Pandas.

The main objective is to improve data quality by identifying missing values, removing duplicate records, correcting data formats, and validating numerical information.

## Dataset Information

- Dataset: E-commerce Orders Dataset
- Total Records: 1,200
- Total Columns: 14
- File Format: Excel (.xlsx)

### Dataset Columns

1. OrderID
2. Date
3. CustomerID
4. Product
5. Quantity
6. UnitPrice
7. ShippingAddress
8. PaymentMethod
9. OrderStatus
10. TrackingNumber
11. ItemsInCart
12. CouponCode
13. ReferralSource
14. TotalPrice

## Project Objectives

- Identify missing or null values.
- Remove duplicate records.
- Correct date and numerical data formats.
- Clean text columns.
- Identify invalid numerical values.
- Validate total price calculations.
- Export the cleaned dataset.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Excel

## Project Workflow

1. Import required libraries.
2. Load the raw dataset.
3. Explore dataset structure.
4. Identify missing values.
5. Handle missing values.
6. Detect and remove duplicates.
7. Correct data formats.
8. Validate numerical values.
9. Perform final data quality checks.
10. Export the cleaned dataset.

## Key Findings

- 309 missing values were identified in CouponCode.
- Missing CouponCode values were replaced with "No Coupon".
- No duplicate rows were found.
- No invalid quantity or price values were found.
- All TotalPrice calculations were verified successfully.

## Output

The project generates:

- Cleaned_Dataset.xlsx
- data_quality_report.txt

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
