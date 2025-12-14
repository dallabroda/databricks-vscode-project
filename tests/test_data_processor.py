"""
Unit tests for DataProcessor class
"""

import pytest
from pyspark.sql import SparkSession
from src.data_processor import DataProcessor


@pytest.fixture(scope="session")
def spark():
    """Create a Spark session for testing"""
    return SparkSession.builder \
        .appName("test") \
        .master("local[*]") \
        .getOrCreate()


def test_clean_string_column(spark):
    """Test string column cleaning"""
    data = [("  JOHN  ",), ("  jane  ",), ("Bob",)]
    df = spark.createDataFrame(data, ["name"])

    result = DataProcessor.clean_string_column(df, "name")
    cleaned_names = [row.name for row in result.collect()]

    assert cleaned_names == ["john", "jane", "bob"]


def test_categorize_salary(spark):
    """Test salary categorization"""
    data = [
        ("John", 35000),
        ("Jane", 50000),
        ("Bob", 70000),
        ("Alice", 90000)
    ]
    df = spark.createDataFrame(data, ["name", "salary"])

    result = DataProcessor.categorize_salary(df)
    categories = {row.name: row.salary_category for row in result.collect()}

    assert categories["John"] == "Low"
    assert categories["Jane"] == "Medium"
    assert categories["Bob"] == "High"
    assert categories["Alice"] == "Very High"


def test_filter_active_records(spark):
    """Test filtering active records"""
    data = [
        ("John", "active"),
        ("Jane", "inactive"),
        ("Bob", "active")
    ]
    df = spark.createDataFrame(data, ["name", "status"])

    result = DataProcessor.filter_active_records(df)
    active_names = [row.name for row in result.collect()]

    assert len(active_names) == 2
    assert "John" in active_names
    assert "Bob" in active_names
    assert "Jane" not in active_names
