def save_parquet(df):
    (
        df.write
        .mode("overwrite")
        .partitionBy("Country")
        .parquet("data/processed/retail_parquet")
    )

    print("Saved Successfully")