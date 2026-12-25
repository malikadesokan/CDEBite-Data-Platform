"""Extract Postgres tables and save to GCS"""

import pandas as pd
from sqlalchemy import create_engine
from python import config


engine = create_engine(
    config.DATABASE_URL
)

def extract_supabase():
    """Load Supabase Postgres tables to GCS buckets as Parquet files"""
    query = f"""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = '{config.SCHEMA}';
    """
    tables = pd.read_sql(query, engine)
    # print(tables)

    for table in tables['table_name']:
        df = pd.read_sql(f'SELECT * FROM "{config.SCHEMA}"."{table}"', engine)
        df["load_time"] = pd.Timestamp.now(tz="UTC")
        df["src"] = "supabase"

        df.to_parquet(
            f"gs://{config.GCS_BUCKET_NAME}/supabase/{table}.parquet",
            engine="pyarrow",
            index=False
        )
    print("Saved Supabase tables to GCS Bucket")


if __name__ == "__main__":
    extract_supabase()
