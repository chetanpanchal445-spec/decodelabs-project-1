# Project Report
## Data Cleaning & Preparation

### 1. Introduction

Data cleaning is an important step in the data analytics process.

The purpose of this project is to clean a raw E-commerce Orders dataset and prepare it for further analysis.

Python and Pandas are used to identify and handle data quality issues.

### 2. Problem Statement

Raw datasets may contain missing values, duplicate records, incorrect data formats, and invalid information.

These problems can affect the accuracy of data analysis.

This project aims to improve dataset quality through systematic cleaning and validation.

### 3. Dataset Description

The dataset contains information about E-commerce orders, customers, products, payments, and shipping.

| Attribute | Details |
|---|---|
| Total Rows | 1,200 |
| Total Columns | 14 |
| Missing Values | 309 |
| Duplicate Rows | 0 |
| File Format | Excel |

### 4. Tools and Technologies

- Python
- Pandas
- NumPy
- Excel
- OpenPyXL

### 5. Methodology

The following steps were performed:

**Step 1: Data Inspection**

Examined dataset structure, columns, data types, and statistical information.

**Step 2: Missing Value Handling**

Identified 309 missing values in the CouponCode column.

Replaced missing values with "No Coupon" based on the assumption that no coupon was used or recorded.

**Step 3: Duplicate Removal**

Checked duplicate records and applied duplicate removal.

No duplicate records were found.

**Step 4: Data Format Correction**

Checked date, numerical, and text columns.

Converted dates and numerical values into appropriate data types.

**Step 5: Data Validation**

Checked invalid quantities, prices, and total price calculations.

**Step 6: Export**

Exported the cleaned dataset into a new Excel file.

### 6. Results

| Cleaning Operation | Result |
|---|---|
| Missing Values Identified | 309 |
| Missing Values Handled | 309 |
| Duplicate Rows Found | 0 |
| Invalid Quantity | 0 |
| Invalid Unit Price | 0 |
| Invalid Total Price | 0 |
| Price Calculation Mismatches | 0 |

### 7. Final Outcome

The dataset was successfully cleaned and validated.

The missing CouponCode values were handled, duplicate records were checked, and numerical calculations were verified.

The final cleaned dataset contains 1,200 rows and 14 columns.

### 8. Conclusion

This project provided practical experience in data cleaning and preparation using Python.

It demonstrates the importance of data quality before performing Exploratory Data Analysis (EDA), visualization, and further analytics.
