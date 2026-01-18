# Importation of none native fuctions
from pyspark.sql.functions import round, col, dayofmonth, month, year, to_date, quarter, substring, concat_ws, when, regexp_replace

# Define the path to the table wind_power_production in the Bronze Lakehouse
bronze_table_path = "abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Bronze.Lakehouse/Tables/dbo/wind_power_production"

# Load the wind_power_production table into a DataFrame
df = spark.read.format("delta").load(bronze_table_path)

# clean and enrich data
df_transformed = (df
    .withColumn("wind_speed", round(col("wind_speed"),2))
    .withColumn("energy_produced", round(col("energy_produced"),2))
    .withColumn("day", dayofmonth(col("date")))
    .withColumn("month", month(col("date")))
    .withColumn("quarter", quarter(col("date")))
    .withColumn("year", year(col("date")))
    .withColumn("time", regexp_replace(col("time"), "-" , ":"  ))
    .withColumn("hour_of_day", substring(col("time"), 1 , 2).cast("int"))
    .withColumn("minute_of_hour", substring(col("time"), 4 , 2).cast("int"))
    .withColumn("second_of_minute", substring(col("time"), 7 , 2).cast("int"))
    .withColumn("time_period", when((col("hour_of_day") >= 5) & (col("hour_of_day")<12), "Morning")
                              .when((col("hour_of_day") >= 12) & (col("hour_of_day")<17), "Afternoon")
                              .when((col("hour_of_day") >= 17) & (col("hour_of_day")<21), "Evening")
                              .otherwise("Night"))
                )
                

# Path to the wind_power_production table in the Silver Lakehouse
silver_table_path = "abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Silvers.Lakehouse/Tables/dbo/wind_power"

# Save the transformed table in the Silver Lakehouse
df_transformed.write.format("delta").mode("overwrite").save(silver_table_path)                