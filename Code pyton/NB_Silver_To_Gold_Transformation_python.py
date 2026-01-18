# Importation of functions
from pyspark.sql import functions as F
from pyspark.sql.window import Window
from pyspark.sql.functions import col
from pyspark.sql.functions import row_number

 
# define the path to the wind_power_production table in the Silver Lakehouse
silver_table_path = "abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Silvers.Lakehouse/Tables/dbo/wind_power"

# Load the wind_power_production table
df = spark.read.format("delta").load(silver_table_path)

 # create the Date Dimension table
date_dim = df.select("date","day","month","quarter","year").distinct() \
            .withColumnRenamed("date","date_id")

# create the Time Dimension table
time_dim  = df.select("time","hour_of_day","minute_of_hour","second_of_minute","time_period").distinct() \
            .withColumnRenamed("time","time_id")

# create the Turbine Dimesion table
turbine_dim = df.select("turbine_name","capacity","location_name","latitude","longitude","region").distinct() \
                .withColumn("turbine_id", row_number().over(Window.orderBy("turbine_name","capacity","location_name","latitude","longitude","region")))

# create the Operational Status Dimesion table
operational_status_dim = df.select("status","responsible_department").distinct() \
                .withColumn("status_id", row_number().over(Window.orderBy("status","responsible_department")))

# Join the dimension tables to the original DataFrame
df = df.join(turbine_dim, ["turbine_name","capacity","location_name","latitude","longitude","region"], "left") \
        .join(operational_status_dim, ["status","responsible_department"], "left")

# Create the Fact table
fact_table = df.select("production_id","date","time","turbine_id","status_id","wind_speed","wind_direction","energy_produced") \
                .withColumnRenamed("date","date_id").withColumnRenamed("time","time_id")

# Define the paths to the Gold tables
gold_date_dim_path ="abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Gold.Lakehouse/Tables/dbo/dim_date"
gold_time_dim_path ="abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Gold.Lakehouse/Tables/dbo/dim_time"
gold_turbine_dim_path ="abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Gold.Lakehouse/Tables/dbo/dim_turbine"
gold_operational_status_dim_path ="abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Gold.Lakehouse/Tables/dbo/dim_operational_status"
gold_fact_table_path ="abfss://WindPowerGeneration@onelake.dfs.fabric.microsoft.com/LH_Wind_Power_Gold.Lakehouse/Tables/dbo/fact_wind_power_production"

# Save the tables in the Gold Lakehouse
date_dim.write.format("delta").mode("overwrite").save(gold_date_dim_path)
time_dim.write.format("delta").mode("overwrite").save(gold_time_dim_path)
turbine_dim.write.format("delta").mode("overwrite").save(gold_turbine_dim_path)
operational_status_dim.write.format("delta").mode("overwrite").save(gold_operational_status_dim_path)
fact_table.write.format("delta").mode("overwrite").save(gold_fact_table_path)
