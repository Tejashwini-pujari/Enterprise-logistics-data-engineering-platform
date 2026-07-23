"""
Data Quality Rules
Enterprise Logistics Platform
"""

def check_not_null(df, columns):
    """
    Check missing values in required columns
    """
    results = {}

    for column in columns:
        missing_count = df[column].isnull().sum()
        results[column] = {
            "missing_count": int(missing_count),
            "status": "PASS" if missing_count == 0 else "FAIL"
        }

    return results


def check_duplicates(df):
    """
    Check duplicate records
    """
    duplicate_count = df.duplicated().sum()

    return {
        "duplicate_records": int(duplicate_count),
        "status": "PASS" if duplicate_count == 0 else "FAIL"
    }


def check_range(df, column, minimum, maximum):
    """
    Check numeric range values
    """

    invalid_count = df[
        (df[column] < minimum) |
        (df[column] > maximum)
    ].shape[0]

    return {
        "column": column,
        "invalid_records": int(invalid_count),
        "status": "PASS" if invalid_count == 0 else "FAIL"
    }


def check_negative_values(df, column):
    """
    Check negative values
    """

    negative_count = df[df[column] < 0].shape[0]

    return {
        "column": column,
        "negative_records": int(negative_count),
        "status": "PASS" if negative_count == 0 else "FAIL"
    }