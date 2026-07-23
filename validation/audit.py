"""
Data Quality Audit Logger
Enterprise Logistics Platform
"""

import json
from datetime import datetime
import os


def create_audit_record(dataset_name, validation_result):
    """
    Create audit record for validation execution
    """

    failed_checks = []

    for check, result in validation_result.items():

        if isinstance(result, dict):

            if result.get("status") == "FAIL":
                failed_checks.append(check)

    status = "FAILED" if failed_checks else "PASSED"


    audit_record = {

        "dataset": dataset_name,

        "execution_time": datetime.now()
        .strftime("%Y-%m-%d %H:%M:%S"),

        "status": status,

        "failed_checks": failed_checks

    }

    return audit_record



def save_audit_log(record):
    """
    Save audit results into JSON file
    """

    log_path = "../logs/data_quality_audit.json"


    os.makedirs(
        "../logs",
        exist_ok=True
    )


    if os.path.exists(log_path):

        with open(log_path, "r") as file:
            logs = json.load(file)

    else:
        logs = []


    logs.append(record)


    with open(log_path, "w") as file:
        json.dump(
            logs,
            file,
            indent=4
        )


    print("Audit record saved successfully")