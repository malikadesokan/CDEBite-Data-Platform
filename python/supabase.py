from datetime import datetime,timezone
import pandas as pd
from sqlalchemy import create_engine
import config
import io
import logging

# import os

storage_client = config.storage_client

bucket = config.bucket

logger = logging.getLogger(__name__)
logging.basicConfig(filename='./extraction_logs.log', format='%(asctime)s | %(levelname)s | %(name)s | %(message)s',level=logging.INFO)

# os.makedirs('downloads', exist_ok=True)
def extract_supabase():
    try:
        engine = create_engine(
        config.DATABASE_URL
        )

        # Get all schemas and tables
        query = """
        SELECT table_schema, table_name
        FROM information_schema.tables
        WHERE table_schema = 'cde_capstone_project';
        """

        df = pd.read_sql(query, engine)

        #logger.info(df)
        for table in df['table_name']:

            tab = f'SELECT * FROM "cde_capstone_project".{table}'

            read_tab = pd.read_sql(tab,engine)

            id_columns = [
                col for col in read_tab.columns
                if col.endswith('_id')
            ]

            for col in id_columns:
                read_tab[col] = read_tab[col].astype('string')

            read_tab['source'] = 'supabase'
            read_tab['load_time'] = datetime.now(timezone.utc).isoformat()

            #read_tab.to_csv(f"downloads/{table}.csv", index=False)

            #parquet_data = read_tab.to_parquet(index=False)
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
                #read_tab,
                content_type='parquet')


            # Display results
            logger.info(f"{table} saved successfully to GCS bucket")

    # Close connection
        engine.dispose()
    except PermissionError as e:
            logger.error("Permission error: %s", e)
            raise RuntimeError("Extraction failed: %s", e) from None
    
    except Exception as e:
        logger.error("Extraction failed: %s",e)
        # raise RuntimeError("Extraction failed: %s", e) from None




if __name__ == '__main__':
    extract_supabase()





