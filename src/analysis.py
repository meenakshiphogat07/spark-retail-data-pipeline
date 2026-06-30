from pyspark.sql.functions import sum, month, year, to_date

def top_products(df):
    return (
        df.groupBy("Description")
        .agg(sum("Quantity").alias("TotalSold"))
        .orderBy("TotalSold", ascending=False)
    )

def top_customers(df):
    return (
        df.groupBy("CustomerID")
        .agg(
            sum("TotalAmount").alias("TotalSpent")
        )
        .orderBy("TotalSpent", ascending=False)
    )

def monthly_sales(df):
    return (
        df.groupBy(
            year("InvoiceDate").alias("Year"),
            month("InvoiceDate").alias("Month")
        )
        .agg(
            sum("TotalAmount").alias("MonthlyRevenue")
        )
        .orderBy("Year", "Month")
    )

def daily_revenue(df):
    return (
        df.withColumn("Date", to_date("InvoiceDate"))
        .groupBy("Date")
        .agg(
            sum("TotalAmount").alias("DailyRevenue")
        )
        .orderBy("Date")
    )

def run_sql_query(spark, df):

    df.createOrReplaceTempView("retail")

    with open("sql/revenue_by_country.sql", "r") as f:
        query = f.read()

    result = spark.sql(query)

    print("\n===== Revenue by Country (SQL) =====")
    result.show(truncate=False)