# Spark Retail Data Pipeline

A production-style Data Engineering project built with **PySpark** that processes a large retail dataset (541,909 records), performs data cleaning, analysis, and stores the cleaned data in optimized Parquet format.

---

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline using Apache Spark.

The pipeline:

- Extracts retail sales data from CSV
- Cleans and validates the data
- Performs business analysis
- Saves processed data as partitioned Parquet files
- Uses Spark SQL for analytical queries

---

## Dataset

**Online Retail Dataset**

- Total Records: **541,909**
- Columns: **8**
- Format: CSV

Columns:

- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

---

## Technologies Used

- Python 3.11
- Apache Spark 3.5
- PySpark
- Spark SQL
- Parquet
- Git
- VS Code

---

## Project Structure

```
spark-retail-data-pipeline/

│
├── data/
│   ├── raw/
│   └── processed/
│
├── sql/
│   └── revenue_by_country.sql
│
├── src/
│   ├── analysis.py
│   ├── extract.py
│   ├── load.py
│   ├── main.py
│   ├── transform.py
│   └── test_spark.py
│
├── requirements.txt
│
└── README.md
```

---

# ETL Pipeline

```
CSV Dataset
      │
      ▼
Extract
      │
      ▼
Data Profiling
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Business Analysis
      │
      ▼
Spark SQL
      │
      ▼
Partitioned Parquet
```

---

# Data Cleaning

The pipeline performs the following cleaning operations:

- Remove duplicate records
- Remove cancelled orders
- Remove negative quantities
- Remove negative prices
- Remove missing Customer IDs
- Calculate TotalAmount

```
TotalAmount = Quantity × UnitPrice
```

---

# Data Quality Checks

The pipeline checks for:

- Missing Values
- Duplicate Rows
- Negative Quantity
- Negative Price
- Cancelled Orders

---

# Business Analysis

The project generates:

- Revenue by Country
- Monthly Sales Trend
- Top Customers
- Spark SQL Analytics

---

# Output

Processed data is stored as:

```
data/processed/retail_parquet/
```

Partitioned by:

```
Country
```

Example:

```
retail_parquet/

Country=Australia/

Country=France/

Country=Germany/

Country=United Kingdom/
```

---

# How to Run

Clone the repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv .venv
```

Activate environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the pipeline

```bash
python src/main.py
```

---

# Sample Output

```
===== BEFORE CLEANING =====

541909

===== AFTER CLEANING =====

524878

===== Revenue by Country =====

United Kingdom
Netherlands
Germany
France
Australia
```

---

# Features

✔ Large Dataset Processing (541K+ rows)

✔ Data Validation

✔ Data Cleaning

✔ Feature Engineering

✔ Spark SQL

✔ Partitioned Parquet Output

✔ Modular Project Structure

✔ Logging

✔ Config File Support

---

# Future Improvements

- Apache Airflow
- Docker
- GitHub Actions CI/CD
- Unit Testing
- AWS S3 Integration
- Delta Lake
- Apache Kafka Streaming

---

# Skills Demonstrated

- Apache Spark
- PySpark
- Spark SQL
- ETL Pipeline Development
- Data Cleaning
- Data Validation
- Feature Engineering
- Data Analysis
- Parquet Storage
- Python
- Git

---

# Author

**Meenakshi**

B.Tech Computer Science Engineering

Aspiring Data Engineer