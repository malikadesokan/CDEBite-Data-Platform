
from google.cloud import storage, bigquery
import os
from datetime import datetime,timezone
import config

def load_s3_to_bq():
    # 2. Initialise clients
    storage_client = config.storage_client
    bigquery_client = config.bigquery_client

    # 3. Identify datasets and their BigQuery tables
    datasets = {
        "app_events": [],
        "driver_gps_pings": []
    }

    # 4. List all objects under the S3 folder
    blobs = storage_client.list_blobs(
        config.BUCKET_NAME,
        prefix=config.PREFIX
    )

    blobs.metadata = {
        "load_time": datetime.now(timezone.utc).isoformat(),
        "source": "S3 Bucket",
        "file_format": "parquet",
    }

    # 5. Filter and group Parquet files
    for blob in blobs:

        file_name = blob.name

    # print(file_name)

        if file_name.lower().endswith(".parquet"):

            parts = file_name.split("/")

            if len(parts) >= 2:

                source_name = parts[2]

                if source_name in datasets:

                    uri = f"gs://{config.BUCKET_NAME}/{file_name}"
                    datasets[source_name].append(uri)


    # # 6. Load each group into BigQuery
    for source_name, uris in datasets.items():

        if not uris:
            print(f"No Parquet files found for {source_name}")
            continue

        table_id = f"{config.PROJECT_ID}.{config.DATASET_ID}.{source_name}"

        job_config = bigquery.LoadJobConfig(
            source_format=bigquery.SourceFormat.PARQUET,
            write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE
        )

        load_job = bigquery_client.load_table_from_uri(
            uris,
            table_id,
            job_config=job_config
        )

        load_job.result()

        table = bigquery_client.get_table(table_id)

        full_id = f"{table.project}.{table.dataset_id}.{table.table_id}"

        original_schema = table.schema

        new_schema = original_schema[:]
        new_schema.append(bigquery.SchemaField("load_time", "DATETIME", mode="NULLABLE" ))
        new_schema.append(bigquery.SchemaField("source_system", "STRING", mode="NULLABLE"))

        table.schema = new_schema

        bigquery_client.update_table(table,['schema'])

        query = f"""
        UPDATE `{full_id}`
            SET 
                load_time = CURRENT_DATETIME(),
                source_system = "s3"
        WHERE TRUE
    """

        query_job = bigquery_client.query(query)
        query_job.result()

        if query_job.state == "DONE":
            print("All Done")
        else:
            print("Something is wrong")

        print(
        f"{source_name}: {len(uris)} files loaded to BigQuery. "
        f"\nTotal table rows: {table.num_rows}"
    )

    print("All data loaded to BigQuery")

if __name__ == "__main__":
    load_s3_to_bq()
