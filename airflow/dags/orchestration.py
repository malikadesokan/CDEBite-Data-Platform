"""Test"""
import os
from datetime import datetime

from python.extract import full_extract
from python.load import full_load
from python.validation import (load_validation_check, extraction_validation_check,
                               dbt_debug_validation_check, dbt_build_validation_check)
from airflow.sdk import DAG

from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.providers.standard.operators.python import PythonOperator, BranchPythonOperator
from airflow.providers.smtp.operators.smtp import EmailOperator


DBT_PROJECT_DIR = "/opt/airflow/cdebite-platform"
DBT_PROFILES_DIR = DBT_PROJECT_DIR


with DAG(
    dag_id="cdebite-orchestration",
    start_date=datetime(2026, 10, 1),
    schedule="@daily",
    default_args={"retries":2},
    catchup=False,
    tags=["cdebite", "data-engineering"]
) as dag:

    # START
    start = EmptyOperator(
        task_id="start"
    )

    # 1. EXTRACTION
    extract = PythonOperator(
        task_id="extraction",
        python_callable=full_extract,
    )

    validate_extraction = BranchPythonOperator(
        task_id="validate_extraction",
        python_callable=extraction_validation_check,
    )

    # 2. LOADING
    load_data = PythonOperator(
        task_id="load_data",
        python_callable=full_load,
    )

    validate_load = BranchPythonOperator(
        task_id="validate_load",
        python_callable=load_validation_check,
    )

    # 3. DBT DEBUG
    dbt_env = {
        "GCP_PROJECT_ID": os.environ.get("GCP_PROJECT_ID"),
        "GOOGLE_APPLICATION_CREDENTIALS": os.environ.get(
            "GOOGLE_APPLICATION_CREDENTIALS"
        ),
    }

    dbt_debug = BashOperator(
        task_id="dbt_debug",
        env=dbt_env,
        append_env=True,
        bash_command=(
            f"dbt debug "
            f"--project-dir {DBT_PROJECT_DIR} "
            f"--profiles-dir {DBT_PROFILES_DIR}"
        ),
    )

    validate_dbt_debug = BranchPythonOperator(
        task_id="validate_dbt_debug",
        python_callable=dbt_debug_validation_check,
    )

    # 4. DBT BUILD
    dbt_build = BashOperator(
        task_id="dbt_build",
        env=dbt_env,
        append_env=True,
        bash_command=(
            f"cd {DBT_PROJECT_DIR} && dbt build"
        ),
        do_xcom_push=True,
    )

    validate_dbt_build = BranchPythonOperator(
        task_id="validate_dbt_build",
        python_callable=dbt_build_validation_check,
    )

    # 5. DBT DOCUMENTATION
    dbt_docs = BashOperator(
        task_id="dbt_docs",
        env=dbt_env,
        append_env=True,
        bash_command=(
            f"cd {DBT_PROJECT_DIR} && dbt docs generate"
        ),
    )

    # FAILURE EMAILS

    extraction_failure_alert = EmailOperator(
        task_id="extraction_failure_alert",
        to=["locaf46266@acebote.com"],
        subject="CDEBite - Extraction Failure {{ ds }}",
        html_content="""
        <p>Hi Abdul,</p>
        <p>There has been a failure with data extraction.</p>
        <p>
        <b>{{ ti.xcom_pull(task_ids="extraction", key="report")
        | replace("\n", "<br>") }}</b>
        </p>
        <p>Best Regards,<br>Abdulmalik</p>
        """,
        from_email="ademolaadesokan12@gmail.com",
        conn_id="email_conn",
    )

    load_failure_alert = EmailOperator(
        task_id="load_failure_alert",
        to=["locaf46266@acebote.com"],
        subject="CDEBite - Loading Failure {{ ds }}",
        html_content="""
        <p>Hi Abdul,</p>
        <p>There has been a failure loading data into BigQuery.</p>
        <p>
        <b>{{ ti.xcom_pull(task_ids="load_data", key="report")
        | replace("\n", "<br>") }}</b>
        </p>
        <p>Best Regards,<br>Abdulmalik</p>
        """,
        from_email="ademolaadesokan12@gmail.com",
        conn_id="email_conn",
    )

    dbt_debug_failure_alert = EmailOperator(
        task_id="dbt_debug_failure_alert",
        to=["locaf46266@acebote.com"],
        subject="CDEBite - dbt Debug Failure {{ ds }}",
        html_content="""
        <p>Hi Abdul,</p>
        <p>There has been a failure with the dbt configuration.</p>
        <p>
        <b>{{ ti.xcom_pull(task_ids="dbt_debug", key="return_value") }}</b>
        </p>
        <p>Best Regards,<br>Abdulmalik</p>
        """,
        from_email="ademolaadesokan12@gmail.com",
        conn_id="email_conn",
    )

    dbt_build_failure_alert = EmailOperator(
        task_id="dbt_build_failure_alert",
        to=["locaf46266@acebote.com"],
        subject="CDEBite - dbt Build Requires Investigation {{ ds }}",
        html_content="""
        <p>Hi Abdul,</p>
        <p>The dbt build has produced results requiring investigation.</p>
        <p>
        <b>{{ ti.xcom_pull(task_ids="dbt_build", key="return_value") }}</b>
        </p>
        <p>Best Regards,<br>Abdulmalik</p>
        """,
        from_email="ademolaadesokan12@gmail.com",
        conn_id="email_conn",
    )

    # COMPLETION EMAIL
    completion_alert = EmailOperator(
        task_id="completion_alert",
        to=["locaf46266@acebote.com"],
        subject="CDEBite - Pipeline Completed {{ ds }}",
        html_content="""
        <p>Hi Abdul,</p>
        <p>The CDEBite data pipeline has completed successfully.</p>
        <p>Extraction, loading, dbt transformation and documentation
        generation have all completed.</p>
        <p>Best Regards,<br>Abdulmalik</p>
        """,
        from_email="ademolaadesokan12@gmail.com",
        conn_id="email_conn",
    )

    # END
    end = EmptyOperator(
        task_id="end",
        trigger_rule="none_failed_min_one_success",
    )

    # DAG Flow

    # Extraction
    start.set_downstream(extract)
    extract.set_downstream(validate_extraction)
    validate_extraction.set_downstream(load_data)
    validate_extraction.set_downstream(extraction_failure_alert)

    # Loading
    load_data.set_downstream(validate_load)
    validate_load.set_downstream(dbt_debug)
    validate_load.set_downstream(load_failure_alert)

    # dbt Debug
    dbt_debug.set_downstream(validate_dbt_debug)
    validate_dbt_debug.set_downstream(dbt_build)
    validate_dbt_debug.set_downstream(dbt_debug_failure_alert)

    # dbt Build
    dbt_build.set_downstream(validate_dbt_build)
    validate_dbt_build.set_downstream(dbt_docs)
    validate_dbt_build.set_downstream(dbt_build_failure_alert)

    # Documentation and completion
    dbt_docs.set_downstream(completion_alert)

    # All terminal paths
    extraction_failure_alert.set_downstream(end)
    load_failure_alert.set_downstream(end)
    dbt_debug_failure_alert.set_downstream(end)
    dbt_build_failure_alert.set_downstream(end)
    completion_alert.set_downstream(end)
