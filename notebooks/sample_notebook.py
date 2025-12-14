# Databricks notebook source
# MAGIC %md
# MAGIC # Sample Databricks Notebook
# MAGIC
# MAGIC This is a sample notebook that demonstrates basic PySpark operations.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Setup

# COMMAND ----------

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg

# Create SparkSession (not needed in Databricks, but required for local execution)
spark = SparkSession.builder \
    .appName("Sample Notebook") \
    .master("local[*]") \
    .getOrCreate()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Create Sample Data

# COMMAND ----------

# Create sample dataframe
data = [
    ("John", "Sales", 50000),
    ("Jane", "Marketing", 60000),
    ("Bob", "Sales", 55000),
    ("Alice", "Engineering", 75000),
    ("Charlie", "Engineering", 70000),
    ("Diana", "Marketing", 65000)
]

columns = ["name", "department", "salary"]
df = spark.createDataFrame(data, columns)

df.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Data Analysis

# COMMAND ----------

# Calculate average salary by department
avg_salary_by_dept = df.groupBy("department").agg(
    count("name").alias("employee_count"),
    avg("salary").alias("avg_salary")
).orderBy(col("avg_salary").desc())

avg_salary_by_dept.show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Save Results

# COMMAND ----------

# Uncomment to save to Delta table
# avg_salary_by_dept.write.format("delta").mode("overwrite").saveAsTable("department_salaries")

print("Analysis complete!")
