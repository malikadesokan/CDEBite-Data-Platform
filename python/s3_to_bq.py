"""Load S3 Parquet files into BigQuery."""

import gcsfs
import pandas as pd
import config
from google.cloud import bigquery

bigquery_client = config.bigquery_client
fs = gcsfs.GCSFileSystem(project=config.PROJECT_ID)

def load_s3_to_bq(folder):
    """Load Parquet files from s3 to BigQuery."""

    data = []

    for file in fs.glob(f"{config.PARQUET_PATH}{folder}{config.OUTER_PARQUET_PATH}"):
        df = pd.read_parquet(f"gs://{file}", engine="pyarrow")
        df["load_time"] = pd.Timestamp.now(tz="UTC")
        df["src"] = "s3"
        data.append(df)

    if not data:
        print(f"No Parquet files found for {folder}")
        return

    df = pd.concat(data, ignore_index=True)

    table_id = f"{config.PROJECT_ID}.landing_layer.{folder}"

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
    load_s3_to_bq("app_events")
    load_s3_to_bq("driver_gps_pings")
