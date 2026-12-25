"""Loads Data from Googlesheets saved in GCS bucket into BigQuery"""
from google.cloud import bigquery
from googlesheets import bucket
import config

print("Loading the Google Sheets data to BigQuery")


def load_googlesheets_to_bq():
    """Loads data from Googlesheets into BigQuery"""
    bigquery_client = config.bigquery_client
    storage_client = config.storage_client

    blobs = storage_client.list_blobs(
        bucket,
        prefix="google_sheets/"
    )

    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.PARQUET,
        autodetect=True,
        write_disposition="WRITE_TRUNCATE"
    )

    for blob in blobs:

        if blob.name.endswith(".parquet"):

            table_name = blob.name.split("/")[-1].replace(".parquet", "")

            gcs_uri = f"{config.BUCKET_PATH}/{blob.name}"

            table_id = (
                f"{config.PROJECT_ID}.landing_layer.{table_name}"
            )

            # print(f'Loading {blob.name}...')

            job = bigquery_client.load_table_from_uri(
                gcs_uri,
                table_id,
                job_config=job_config
            )

            # print("Job Done")

            job.result()

            # print(f'Successfully loaded {table_name} into BigQuery')


print("Loading Google Sheets Data to BigQuery completed")


if __name__ == "__main__":
    load_googlesheets_to_bq()

