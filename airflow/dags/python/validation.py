"""Test2"""
import re

def extraction_validation_check(ti):
    """Validates Extraction before loading to BigQuery"""
    extraction_status = ti.xcom_pull(
        task_ids="extraction",
        key="return_value"
    )
    success_message = "All data extraction processes completed successfully"
    if extraction_status and success_message in extraction_status:
        return "load_data"
    return "extraction_failure_alert"

def load_validation_check(ti):
    """Validates that data loads successfully before dbt debug"""
    load_status = ti.xcom_pull(
        task_ids="load_data",
        key="return_value"
    )
    success_message = "Data loaded successfully into BigQuery from all sources"

    if load_status and success_message in load_status:
        return "dbt_debug"
    return "load_failure_alert"

def dbt_debug_validation_check(ti):
    """Validates dbt debug before building"""
    debug_status = ti.xcom_pull(
        task_ids="dbt_debug",
        key="return_value"
    )
    success_message = "All checks passed!"
    if debug_status and success_message in debug_status:
        return "dbt_build"
    return "dbt_debug_failure_alert"

def dbt_build_validation_check(ti):
    """Validates dbt build"""
    dbt_build_result = ti.xcom_pull(
        task_ids="dbt_build",
        key="return_value"
    )
    failure_pattern = r"(WARN|ERROR|SKIP|NO-OP)=[1-9]\d*"
    if re.search(
        failure_pattern,
        dbt_build_result
    ):
        return "dbt_build_failure_alert"
    return "dbt_docs"
