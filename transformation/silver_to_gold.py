"""
Silver to Gold Transformation
Enterprise Logistics Platform

Purpose:
- Read cleaned Silver datasets
- Join datasets
- Create business-ready Gold tables
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    avg,
    max,
    count,
    when,
    current_timestamp
)

import os


# ---------------------------------
# Spark Session
# ---------------------------------

spark = SparkSession.builder \
    .appName("SilverToGoldLogistics") \
    .getOrCreate()


# ---------------------------------
# Paths
# ---------------------------------

SILVER_PATH = "../data/silver"
GOLD_PATH = "../data/gold"


os.makedirs(
    GOLD_PATH,
    exist_ok=True
)


# =================================
# 1. Delivery Performance Gold Table
# =================================

def create_delivery_performance():

    print("Creating delivery performance table...")


    delivery = spark.read.parquet(
        f"{SILVER_PATH}/delivery_events"
    )


    customers = spark.read.parquet(
        f"{SILVER_PATH}/master/customers"
    )


    gps = spark.read.parquet(
        f"{SILVER_PATH}/gps"
    )


    weather = spark.read.parquet(
        f"{SILVER_PATH}/weather"
    )


    # Join delivery with customer

    result = delivery.join(
        customers,
        "customer_id",
        "left"
    )


    # Join GPS information

    result = result.join(
        gps,
        "delivery_id",
        "left"
    )


    # Add weather information

    result = result.join(
        weather,
        "location",
        "left"
    )


    result = result.withColumn(
        "processed_time",
        current_timestamp()
    )


    result.write.mode("overwrite") \
        .parquet(
            f"{GOLD_PATH}/delivery_performance"
        )



# =================================
# 2. Vehicle Performance Gold Table
# =================================

def create_vehicle_performance():

    print("Creating vehicle performance table...")


    vehicles = spark.read.parquet(
        f"{SILVER_PATH}/master/vehicles"
    )


    telemetry = spark.read.parquet(
        f"{SILVER_PATH}/telemetry"
    )


    gps = spark.read.parquet(
        f"{SILVER_PATH}/gps"
    )


    result = vehicles.join(
        telemetry,
        "vehicle_id",
        "left"
    )


    result = result.join(
        gps,
        "vehicle_id",
        "left"
    )


    result = result.groupBy(
        "vehicle_id"
    ).agg(

        avg(
            "fuel_level_percent"
        ).alias(
            "average_fuel"
        ),

        avg(
            "engine_temperature_c"
        ).alias(
            "average_temperature"
        ),

        max(
            "speed_kmph"
        ).alias(
            "maximum_speed"
        )

    )


    result.write.mode("overwrite") \
        .parquet(
            f"{GOLD_PATH}/vehicle_performance"
        )



# =================================
# 3. Route Analysis Gold Table
# =================================

def create_route_analysis():

    print("Creating route analysis table...")


    gps = spark.read.parquet(
        f"{SILVER_PATH}/gps"
    )


    traffic = spark.read.parquet(
        f"{SILVER_PATH}/traffic"
    )


    weather = spark.read.parquet(
        f"{SILVER_PATH}/weather"
    )


    result = gps.join(
        traffic,
        "location",
        "left"
    )


    result = result.join(
        weather,
        "location",
        "left"
    )


    result = result.withColumn(
        "delay_risk",
        when(
            (col("traffic_level") == "HIGH") |
            (col("weather_condition") == "RAIN"),
            "HIGH"
        )
        .otherwise(
            "LOW"
        )
    )


    result.write.mode("overwrite") \
        .parquet(
            f"{GOLD_PATH}/route_analysis"
        )



# =================================
# Main Execution
# =================================

if __name__ == "__main__":


    create_delivery_performance()

    create_vehicle_performance()

    create_route_analysis()


    print(
        "Silver to Gold transformation completed successfully"
    )


    spark.stop()