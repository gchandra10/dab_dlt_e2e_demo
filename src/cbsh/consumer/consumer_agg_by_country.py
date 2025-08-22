from pyspark.sql import functions as F
import dlt

@dlt.table(
    name="consumer_agg_by_country",
    comment="Aggregated consumer data by country",
    table_properties={"quality": "gold"}
)
def consumer_agg_by_country():
    """
    This function aggregates consumer data by country.
    It reads from the 'consumer' table, groups the data by 'country',
    and computes the total number of consumers and the average age for each country.
    """
    # logger = get_logger("consumer_agg_by_country")
    # logger.info("Starting aggregation of consumer data by country.")

    # Read data from the 'consumer' table
    df = dlt.read("consumer_silver")

    # Perform aggregation
    agg_df = (
        df.groupBy("country")
        .agg(
            F.count("*").alias("total_consumers"),
            F.avg("salary").alias("average_salary")
        )
        .orderBy("country")
    )
    
    # logger.info("Aggregation completed successfully.")
    
    return agg_df