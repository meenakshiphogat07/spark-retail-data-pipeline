from pyspark.sql import SparkSession
from transform import clean_data
from pyspark.sql.functions import sum, round
from analysis import (
    top_products,
    top_customers,
    monthly_sales,
    daily_revenue,
    run_sql_query
)
from load import save_parquet

# Create Spark Session
spark = (
    SparkSession.builder
    .appName("Retail Data Pipeline")
    .getOrCreate()
)

# Read CSV file
df = (
    spark.read
    .option("header", "true")
    .option("inferSchema", "true")
    .csv("data/raw/online_retail.csv")
)

print("===== BEFORE CLEANING =====")
print(df.count())

cleaned_df = clean_data(df)
run_sql_query(spark, cleaned_df)

print("\n===== AFTER CLEANING =====")
print(cleaned_df.count())

print("\n===== CLEANED DATA =====")
cleaned_df.select(
    "InvoiceNo",
    "Description",
    "Quantity",
    "UnitPrice",
    "TotalAmount"
).show(10, truncate=False)

print("\n===== Revenue by Country =====")

country_revenue = (
    cleaned_df
    .groupBy("Country")
    .agg(
        round(sum("TotalAmount"), 2).alias("TotalRevenue")
    )
    .orderBy("TotalRevenue", ascending=False)
)

country_revenue.show(10, truncate=False)

print("\n===== Top 10 Best Selling Products =====")

top_products(cleaned_df).show(10, truncate=False)

print("\n===== Top 10 Customers =====")

top_customers(cleaned_df).show(10, truncate=False)

print("\n===== Monthly Sales Trend =====")

monthly_sales(cleaned_df).show(truncate=False)

print("\n===== Daily Revenue =====")

daily_revenue(cleaned_df).show(20, truncate=False)

save_parquet(cleaned_df)

spark.stop()

