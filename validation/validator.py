"""
Data Validator Engine
Enterprise Logistics Platform
"""

import pandas as pd
import os

from quality_rules import (
    check_not_null,
    check_duplicates,
    check_range,
    check_negative_values
)


def validate_gps(file_path):
    """
    Validate GPS tracking data
    """

    df = pd.read_csv(file_path)

    results = {}

    # Check mandatory columns
    results["null_check"] = check_not_null(
        df,
        [
            "gps_event_id",
            "vehicle_id",
            "delivery_id",
            "latitude",
            "longitude"
        ]
    )

    # Check duplicate records
    results["duplicate_check"] = check_duplicates(df)

    # Latitude validation
    results["latitude_range"] = check_range(
        df,
        "latitude",
        -90,
        90
    )

    # Longitude validation
    results["longitude_range"] = check_range(
        df,
        "longitude",
        -180,
        180
    )

    # Speed validation
    results["speed_check"] = check_negative_values(
        df,
        "speed_kmph"
    )

    return results


def validate_telemetry(file_path):
    """
    Validate vehicle sensor data
    """

    df = pd.read_csv(file_path)

    results = {}

    results["null_check"] = check_not_null(
        df,
        [
            "telemetry_id",
            "vehicle_id",
            "timestamp"
        ]
    )

    results["duplicate_check"] = check_duplicates(df)

    results["temperature_range"] = check_range(
        df,
        "engine_temperature_c",
        0,
        150
    )

    results["fuel_range"] = check_range(
        df,
        "fuel_level_percent",
        0,
        100
    )

    results["negative_check"] = check_negative_values(
        df,
        "tire_pressure_psi"
    )

    return results


def run_validation():
    """
    Main validation execution
    """

    base_path = "../data/raw"

    gps_file = os.path.join(
        base_path,
        "gps",
        "gps_tracking.csv"
    )

    telemetry_file = os.path.join(
        base_path,
        "telemetry",
        "vehicle_telemetry.csv"
    )

    print("GPS Validation Result")
    print("--------------------")
    print(validate_gps(gps_file))


    print("\nTelemetry Validation Result")
    print("--------------------------")
    print(validate_telemetry(telemetry_file))


if __name__ == "__main__":
    run_validation()