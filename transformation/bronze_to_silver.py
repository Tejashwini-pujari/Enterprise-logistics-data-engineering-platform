"""
Bronze to Silver Transformation
Enterprise Logistics Platform

Purpose:
- Read raw logistics data
- Clean and standardize data
- Remove duplicates
- Handle missing values
- Write cleaned Silver datasets
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    when,
    trim,
    upper,
    current_timestamp
)

import os


# -----------------------------
# Create Spark Session
# -----------------------------

spark = SparkSession.builder \
    .appName("BronzeToSilverLogistics") \
    .getOrCreate()


# -----------------------------
# Paths
# -----------------------------

RAW_PATH = "../data/raw"
SILVER_PATH = "../data/silver"


# Create silver folder

os.makedirs(
    SILVER_PATH,
    exist_ok=True
)


# =====================================================
# DELIVERY EVENTS CLEANING
# =====================================================

def clean_delivery_events():

    print("Cleaning delivery events...")

    df = spark.read.csv(
        f"{RAW_PATH}/delivery_events",
        header=True,
        inferSchema=True
    )


    # Remove duplicates

    df = df.dropDuplicates()


    # Remove records without delivery id

    df = df.filter(
        col("delivery_id").isNotNull()
    )


    # Standardize status

    if "status" in df.columns:

        df = df.withColumn(
            "status",
            upper(trim(col("status")))
        )


    # Add processing timestamp

    df = df.withColumn(
        "processed_time",
        current_timestamp()
    )


    df.write.mode("overwrite") \
        .parquet(
            f"{SILVER_PATH}/delivery_events"
        )


# =====================================================
# GPS CLEANING
# =====================================================

def clean_gps():

    print("Cleaning GPS data...")


    df = spark.read.csv(
        f"{RAW_PATH}/gps",
        header=True,
        inferSchema=True
    )


    # Remove duplicate GPS events

    df = df.dropDuplicates(
        ["gps_event_id"]
    )


    # Remove invalid latitude longitude

    df = df.filter(
        (col("latitude").between(-90,90)) &
        (col("longitude").between(-180,180))
    )


    # Replace negative speed

    df = df.withColumn(
        "speed_kmph",
        when(
            col("speed_kmph") < 0,
            0
        )
        .otherwise(
            col("speed_kmph")
        )
    )


    df.write.mode("overwrite") \
        .parquet(
            f"{SILVER_PATH}/gps"
        )


# =====================================================
# TELEMETRY CLEANING
# =====================================================

def clean_telemetry():

    print("Cleaning telemetry...")


    df = spark.read.csv(
        f"{RAW_PATH}/telemetry",
        header=True,
        inferSchema=True
    )


    df = df.dropDuplicates(
        ["telemetry_id"]
    )


    # Fuel validation

    df = df.filter(
        col("fuel_level_percent")
        .between(0,100)
    )


    # Temperature validation

    df = df.filter(
        col("engine_temperature_c")
        .between(0,150)
    )


    df.write.mode("overwrite") \
        .parquet(
            f"{SILVER_PATH}/telemetry"
        )


# =====================================================
# WEATHER CLEANING
# =====================================================

def clean_weather():

    print("Cleaning weather...")


    df = spark.read.csv(
        f"{RAW_PATH}/weather",
        header=True,
        inferSchema=True
    )


    df = df.dropDuplicates()


    # Remove negative rainfall

    df = df.withColumn(
        "rainfall_mm",
        when(
            col("rainfall_mm") < 0,
            0
        )
        .otherwise(
            col("rainfall_mm")
        )
    )


    # Standardize condition

    df = df.withColumn(
        "weather_condition",
        upper(
            trim(
                col("weather_condition")
            )
        )
    )


    df.write.mode("overwrite") \
        .parquet(
            f"{SILVER_PATH}/weather"
        )



# =====================================================
# TRAFFIC CLEANING
# =====================================================

def clean_traffic():

    print("Cleaning traffic...")


    df = spark.read.csv(
        f"{RAW_PATH}/traffic",
        header=True,
        inferSchema=True
    )


    df = df.dropDuplicates()


    if "traffic_level" in df.columns:

        df = df.withColumn(
            "traffic_level",
            upper(
                trim(
                    col("traffic_level")
                )
            )
        )


    df.write.mode("overwrite") \
        .parquet(
            f"{SILVER_PATH}/traffic"
        )



# =====================================================
# MASTER DATA CLEANING
# =====================================================

def clean_master():

    print("Cleaning master data...")


    master_path = f"{RAW_PATH}/master"


    df = spark.read.csv(
        master_path,
        header=True,
        inferSchema=True
    )


    df = df.dropDuplicates()


    df.write.mode("overwrite") \
        .parquet(
            f"{SILVER_PATH}/master"
        )



# =====================================================
# MAIN EXECUTION
# =====================================================


if __name__ == "__main__":


    clean_delivery_events()

    clean_gps()

    clean_telemetry()

    clean_weather()

    clean_traffic()

    clean_master()


    print(
        "Bronze to Silver transformation completed successfully"
    )


    spark.stop()