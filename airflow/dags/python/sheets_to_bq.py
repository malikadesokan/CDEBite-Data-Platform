"""Load S3 Parquet files into BigQuery."""

import gcsfs
import pandas as pd
from google.cloud import bigquery
from python import config

bigquery_client = config.bigquery_client
fs = gcsfs.GCSFileSystem(project=config.PROJECT_ID)

def load_gsheets_to_bq():
    """Loading Googlesheet Data to BigQuery"""

    data = []

    for file in fs.glob(f"{config.GCS_BUCKET_NAME}/google_sheets/*.parquet"):
        df = pd.read_parquet(f"gs://{file}", engine="pyarrow")
        df["load_time"] = pd.Timestamp.now(tz="UTC")
        df["src"] = "googlesheets"
        data.append(df)

        table_name = file.split("/")[-1].replace(".parquet", "")

        table_id = f"{config.PROJECT_ID}.landing_layer.{table_name}"

        job = bigquery_client.load_table_from_dataframe(
                df,
                table_id,
                job_config=bigquery.LoadJobConfig(
                    write_disposition="WRITE_TRUNCATE"
                )
        )

        job.result()
        print(f"Loaded {job.output_rows} rows into {table_id}")

if __name__ == "__main__":
    load_gsheets_to_bq()
