import os
os.environ["PYSPARK_PYTHON"] = "python"
os.environ["PYSPARK_DRIVER_PYTHON"] = "python"

from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("DataCleans").getOrCreate()

df = spark.read.csv("cricketplayer.csv", header=True)

clean_df = df.dropna()

clean_df.write.mode("overwrite").csv("output")

print("Data Cleaning Completed")

#clean_df.show()

masked_df = clean_df.withColumn("masked_df",concat(lit("***"),substring("runs",2,3)))

masked_df.show()

#run rebulid in wsl run this 
# docker run --rm -v "/mnt/d/LOCAL D/VSCODE/pyspark-k8s-project/app:/app" pyspark-app:1.0
# run in vscode 
# docker run --rm -v "D:\LOCAL D\VSCODE\pyspark-k8s-project\app:/app" pyspark-app:1.0
