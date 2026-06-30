from pyspark.sql import DataFrame
from pyspark.sql.functions import col, round

def clean_data(df: DataFrame) -> DataFrame:
    """
    Cleans the retail dataset.
    """

    cleaned_df = (
        df.dropDuplicates()
          .dropna(subset=["Description"])
          .filter(df.Quantity > 0)
          .filter(df.UnitPrice > 0)
    )

    cleaned_df = cleaned_df.withColumn(
    "TotalAmount",
    round(col("Quantity") * col("UnitPrice"), 2)
    )

    return cleaned_df