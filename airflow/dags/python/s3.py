"""Extracts data from s3 and saves it into GCS bucket"""
import logging
import gcsfs
import boto3
from python import config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

s3 = boto3.client('s3',
                  aws_access_key_id=config.aws_access_key,
                  aws_secret_access_key=config.aws_secret_key,
                  region_name=config.aws_region,
                  )

aws_bucket = config.aws_bucket_name

storage_client = config.storage_client

fs = gcsfs.GCSFileSystem(project=config.PROJECT_ID)

paginator = s3.get_paginator("list_objects_v2")

def extract_s3():
    """Loads Partitioned Parquet Files from s3 to GCS bucket"""
    for page in paginator.paginate(Bucket=aws_bucket):
        for file in page.get("Contents", []):
            key = file["Key"]

            if key.endswith(".parquet"):
                obj = s3.get_object(
                    Bucket=config.aws_bucket_name,
                    Key=key
                )

                with fs.open(f"{config.GCS_BUCKET_NAME}/s3/{key}", "wb") as f:
                    f.write(obj["Body"].read())

                logging.info(f"Uploaded %s to GCS {key}")

if __name__ == "__main__":
    extract_s3()
