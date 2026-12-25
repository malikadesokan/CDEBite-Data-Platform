"""Test1"""
import os
from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.empty import EmptyOperator

DBT_PROJECT_DIR = "/opt/airflow/cdebite-platform"
DBT_PROFILES_DIR = DBT_PROJECT_DIR

with DAG(
    dag_id="cde_test1",
    start_date=datetime(2026, 10, 1),
    schedule=None
):

    start = EmptyOperator(
        task_id="start"
    )

    extract = BashOperator(
        task_id="run_s3_extraction",
        bash_command="python3 /opt/airflow/python/s3.py",
    )

    extract_2 = BashOperator(
        task_id="run_sheet_extraction",
        bash_command="python3 /opt/airflow/python/googlesheets.py",
    )

    extract_3 = BashOperator(
        task_id="run_supabase_extraction",
        bash_command="python3 /opt/airflow/python/supabase.py",
    )

    load_s3_to_bq = BashOperator(
        task_id="s3_to_bq",
        bash_command="python3 /opt/airflow/python/s3_to_bq.py",
    )

    load_supabase_to_bq = BashOperator(
        task_id="supabase_to_bq",
        bash_command="python3 /opt/airflow/python/supabase_to_bq.py",
    )

    load_sheets_to_bq = BashOperator(
        task_id="sheets_to_bq",
        bash_command="python3 /opt/airflow/python/sheets_to_bq.py",
    )

    dbt_debug = BashOperator(
        task_id="dbt_debug",
        env={
                "GCP_PROJECT_ID": os.environ.get("GCP_PROJECT_ID"),
                "GOOGLE_APPLICATION_CREDENTIALS": "/opt/airflow/credentials.json",
        },

        append_env=True,

        bash_command=(
            f"dbt debug "
            f"--project-dir {DBT_PROJECT_DIR} "
            f"--profiles-dir {DBT_PROFILES_DIR}"
        ),
    )

    dbt_build = BashOperator(
        task_id="dbt_build",
        bash_command=f"cd {DBT_PROJECT_DIR} && dbt build"
    )

    # dbt_intermediate = BashOperator(
    #     task_id="dbt_intermediate",
    #     bash_command=f"cd {DBT_PROJECT_DIR} && dbt build --select path:models/intermediate --target prod"
    # )

    # dbt_mart = BashOperator(
    #     task_id="dbt_mart",
    #     bash_command=f"cd {DBT_PROJECT_DIR} && dbt build --select path:models/mart --target prod"
    # )

    end = EmptyOperator(
        task_id="end"
    )


(
    start 
    >> extract 
    >> extract_2 
    >> extract_3 
    >> load_sheets_to_bq 
    >> load_s3_to_bq 
    >> load_supabase_to_bq 
    >> dbt_debug 
    >> dbt_build 
    >> end
)
