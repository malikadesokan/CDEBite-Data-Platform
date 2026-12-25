"""Extracts data from s3 and saves it into GCS bucket"""
from datetime import datetime, timezone
from io import BytesIO
import logging
import boto3
import pandas as pd
import config


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)


# Connects to AWS S3
s3 = boto3.client('s3',
                  aws_access_key_id=config.aws_access_key,
                  aws_secret_access_key=config.aws_secret_key,
                  region_name=config.aws_region)

# Specify bucket name
BUCKET_NAME = config.bucket_name

# Create paginator
paginator = s3.get_paginator('list_objects_v2')

# Store extracted DataFrames
dataframes = {}

# Connect to GCS bucket

storage_client = config.storage_client

bucket = config.bucket


# Iterate through all folders and files
logging.info("Data Extraction commencing ...")


def extract_s3():
    """Extracts the data from s3 into GCS bucket"""
    try:
        for page in paginator.paginate(Bucket=BUCKET_NAME):

            for file in page.get('Contents', []):

                file_name = file['Key']

                if file_name.lower().endswith('.parquet'):

                    obj = s3.get_object(
                        Bucket=BUCKET_NAME,
                        Key=file_name
                    )

                    file_content = obj['Body'].read()

                    pd.read_parquet(BytesIO(file_content))

                    blob = bucket.blob(f's3/{file_name}')

                    blob.metadata = {
                        "load_time": datetime.now(timezone.utc).isoformat(),
                        "source": "S3 Bucket",
                        "file_format": "parquet",
                    }

                    blob.upload_from_string(
                        file_content, content_type='parquet')

                    datetime.now(timezone.utc).isoformat()

    except PermissionError as e:
        logging.info("Permission error: %s", e)
        raise RuntimeError(f"Extraction failed: {e}") from None

    except Exception as e:
        logging.info("Extraction failed: %s", e)
        raise RuntimeError(f"Extraction failed: {e}") from None


logging.info("All partitioned parquet saved successfully to GCS bucket")

if __name__ == '__main__':
    extract_s3()
