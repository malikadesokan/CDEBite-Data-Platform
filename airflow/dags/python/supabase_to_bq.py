"""Load Supabase files into BigQuery."""
import uuid
import gcsfs
import pandas as pd
from google.cloud import bigquery
from python import config

bigquery_client = config.bigquery_client
fs = gcsfs.GCSFileSystem(project=config.PROJECT_ID)

def load_supabase_to_bq():
    """Load Supabase Postgres data into BigQuery"""

    data = []

    for file in fs.glob(f"{config.GCS_BUCKET_NAME}/supabase/*.parquet"):
        df = pd.read_parquet(f"gs://{file}", engine="pyarrow")
        for col in df.columns:
            if col.endswith("_id"):
                df[col] = df[col].apply(
                    lambda x: str(uuid.UUID(bytes=x))
                    if isinstance(x,bytes) else str(x)
                ).astype("string")
        df["load_time"] = pd.Timestamp.now(tz="UTC")
        df["src"] = "supabase"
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
    load_supabase_to_bq()
