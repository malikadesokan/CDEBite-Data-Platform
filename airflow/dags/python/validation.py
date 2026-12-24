import re

def extraction_validation_check(ti):

        extraction_status = ti.xcom_pull(
            task_ids="extraction",
            key="return_value"
        )

        if extraction_status and (
            "All data extraction processes completed successfully"
            in extraction_status
        ):
            return "load_data"

        else:

            return "extraction_failure_alert"


def load_validation_check(ti):

    load_status = ti.xcom_pull(
        task_ids="load_data",
        key="return_value"
    )

    if load_status and (
        "Data loaded successfully into BigQuery from all sources"
        in load_status
    ):
        return "dbt_debug"
    else:

        return "load_failure_alert"
    

def dbt_debug_validation_check(ti):

    debug_status = ti.xcom_pull(
        task_ids="dbt_debug",
        key="return_value"
    )

    if debug_status and "All checks passed!" in debug_status:
        return "dbt_build"
    else:
        return "dbt_debug_failure_alert"
    

def dbt_build_validation_check(ti):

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
    else:
        return "dbt_docs"