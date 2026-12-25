"""Test2"""
import re

def extraction_validation_check(ti):
    """Validates Extraction before loading to BigQuery"""

    extraction_status = ti.xcom_pull(
        task_ids="extraction",
        key="return_value"
    )

    if extraction_status and (
        "All data extraction processes completed successfully"
        in extraction_status
    ):
        return "load_data"

    return "extraction_failure_alert"

def load_validation_check(ti):
    """Validates that data loads successfully before dbt debug"""

    load_status = ti.xcom_pull(
        task_ids="load_data",
        key="return_value"
    )

    if load_status and (
        "Data loaded successfully into BigQuery from all sources"
        in load_status
    ):
        return "dbt_debug"
    return "load_failure_alert"

def dbt_debug_validation_check(ti):
    """Validates dbt debug before building"""

    debug_status = ti.xcom_pull(
        task_ids="dbt_debug",
        key="return_value"
    )

    if debug_status and "All checks passed!" in debug_status:
        return "dbt_build"
    return "dbt_debug_failure_alert"

def dbt_build_validation_check(ti):
    """Validates dbt build"""

    dbt_build_result = ti.xcom_pull(
        task_ids="dbt_build",
        key="return_value"
    )

    if not dbt_build_result:
        return "dbt_build_failure_alert"

    if re.search(
        r"(WARN|ERROR|SKIP|NO-OP)=[1-9]\d*",
        dbt_build_result
    ):
        return "dbt_build_failure_alert"
    return "dbt_docs"
