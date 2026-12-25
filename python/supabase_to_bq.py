"""Loads tables from Supabase Postgres into BigQuery"""
from google.cloud import bigquery
import config

print("Loading Supabase Postgres to BigQuery")


def load_supabase_to_bq():
    """Loads Data from Supabase Postgres into BigQuery"""
    bigquery_client = config.bigquery_client
    storage_client = config.storage_client

    blobs = storage_client.list_blobs(
        config.bucket,
        prefix="supabase/"
    )

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        autodetect=False,
        create_disposition="CREATE_IF_NEEDED",
        write_disposition="WRITE_TRUNCATE"
    )

    for blob in blobs:

        if blob.name.endswith(".parquet"):

            table_name = blob.name.split("/")[-1].replace(".parquet", "")

            gcs_uri = f"{config.BUCKET_PATH}/{blob.name}"

            table_id = (
                f"cdebite-v2-516921.landing_layer.{table_name}"
            )

            # print(f'Loading {blob.name}...')

            job = bigquery_client.load_table_from_uri(
                gcs_uri,
                table_id,
                job_config=job_config
            )

            # print("Job Done")

            job.result()

            # print(f'Successfully loaded all tables into BigQuery')


print("Successfully loaded all tables into BigQuery'")


if __name__ == "__main__":
    load_supabase_to_bq()
