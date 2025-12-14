"""
Sample data processing module for Databricks
"""

from pyspark.sql import DataFrame
from pyspark.sql.functions import col, when, lower, trim


class DataProcessor:
    """
    A sample data processor class for common data transformations
    """

    @staticmethod
    def clean_string_column(df: DataFrame, column_name: str) -> DataFrame:
        """
        Clean a string column by trimming whitespace and converting to lowercase

        Args:
            df: Input DataFrame
            column_name: Name of the column to clean

        Returns:
            DataFrame with cleaned column
        """
        return df.withColumn(
            column_name,
            lower(trim(col(column_name)))
        )

    @staticmethod
    def categorize_salary(df: DataFrame, salary_column: str = "salary") -> DataFrame:
        """
        Add a salary category column based on salary ranges

        Args:
            df: Input DataFrame with salary column
            salary_column: Name of the salary column

        Returns:
            DataFrame with added salary_category column
        """
        return df.withColumn(
            "salary_category",
            when(col(salary_column) < 40000, "Low")
            .when(col(salary_column) < 60000, "Medium")
            .when(col(salary_column) < 80000, "High")
            .otherwise("Very High")
        )

    @staticmethod
    def filter_active_records(df: DataFrame, status_column: str = "status") -> DataFrame:
        """
        Filter to keep only active records

        Args:
            df: Input DataFrame
            status_column: Name of the status column

        Returns:
            DataFrame with only active records
        """
        return df.filter(col(status_column) == "active")
