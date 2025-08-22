import pytest
from databricks.connect import DatabricksSession
from pyspark.testing.utils import assertDataFrameEqual, assertSchemaEqual 
from pyspark.sql.types import StructType, StructField, StringType, IntegerType
import sys
import os

@pytest.fixture(scope="module")
def spark_session():
    try:
        return DatabricksSession.builder.serverless(True).getOrCreate()
    except ImportError:
        print("No Databricks Connect, build and return local SparkSession")
        exit(1)
    
def test_row_count(spark_session):
    df = spark_session.read.table("dltmeta_catalog_dev.default.consumer_agg_by_country")
    assert df.count() == 3
    
def test_column_order(spark_session):
    df = spark_session.read.table("dltmeta_catalog_dev.default.consumer_agg_by_country")
    assert all(col in df.columns for col in ["country", "total_consumers", "average_salary"])


def test_row_count1(spark_session):
    df = spark_session.read.table("dltmeta_catalog_dev.default.consumer_agg_by_country")
    assert df.count() > 3
