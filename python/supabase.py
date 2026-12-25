"""Loads tables from Supabase Postgres into GCS Bucket"""
import io
from datetime import datetime, timezone
import logging
import pandas as pd
from sqlalchemy import create_engine
import config


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)


storage_client = config.storage_client

bucket = config.bucket

logging.info("Extracting data from supabase postgres")


def extract_supabase():
    """Extracts data from supabase postgres into GCS bucket"""
    try:
        engine = create_engine(
            config.DATABASE_URL
        )

        # Get all schemas and tables
        query = f"""
        SELECT table_schema, table_name
        FROM information_schema.tables
        WHERE table_schema = {config.bucket_name};
        """

        df = pd.read_sql(query, engine)

        for table in df['table_name']:

            tab = f'SELECT * FROM "{config.bucket_name}".{table}'

            read_tab = pd.read_sql(tab, engine)

            id_columns = [
                col for col in read_tab.columns
                if col.endswith('_id')
            ]

            for col in id_columns:
                read_tab[col] = read_tab[col].astype('string')

            read_tab['source'] = 'supabase'
            read_tab['load_time'] = datetime.now(timezone.utc).isoformat()

            parquet_buffer = io.BytesIO()

            read_tab.to_parquet(
                parquet_buffer,
                index=False,
                engine='pyarrow')

            parquet_buffer.seek(0)

            blob = bucket.blob(
                f'supabase/{table}.parquet'
            )

            blob.metadata = {
                "load_time": datetime.now(timezone.utc).isoformat(),
                "source": "Supabase Postgres Database",
                "file_format": "parquet",
            }

            blob.upload_from_file(parquet_buffer,
                                  content_type='parquet')

        engine.dispose()
    except PermissionError as e:
        logging.info("Permission error: %s", e)

    except Exception as e:
        logging.info("Extraction failed: %s", e)


logging.info("All tables saved successfully to GCS bucket")


if __name__ == '__main__':
    extract_supabase()
