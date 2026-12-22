from datetime import datetime,timezone
import boto3
import pandas as pd
import config
from io import BytesIO
import logging


# 1. Connect to AWS S3
s3 = boto3.client('s3',
                  aws_access_key_id = config.aws_access_key,
                  aws_secret_access_key = config.aws_secret_key,
                  region_name = config.aws_region)

# 2. Specify bucket name
bucket_name = 'cde-capstone-project'

# 3. Create paginator
paginator = s3.get_paginator('list_objects_v2')

# 4. Store extracted DataFrames
dataframes = {}

# Connect to GCS bucket

storage_client = config.storage_client

bucket = config.bucket

logger = logging.getLogger(__name__)

logging.basicConfig(filename='./extraction_logs.log', format='%(asctime)s | %(levelname)s | %(name)s | %(message)s',level=logging.INFO)

# 5. Iterate through all folders and files
def extract_s3():
    try:
        for page in paginator.paginate(Bucket=bucket_name):

            for file in page.get('Contents', []):

                file_name = file['Key']

                # Extract only Parquet files
                if file_name.lower().endswith('.parquet'):

                    obj = s3.get_object(
                        Bucket=bucket_name,
                        Key=file_name
                    )

                    file_content = obj['Body'].read()

                    # Read Parquet file into DataFrame
                    df = pd.read_parquet(BytesIO(file_content))

                    blob = bucket.blob(f's3/{file_name}')
                    
                    blob.metadata = {
                                "load_time": datetime.now(timezone.utc).isoformat(),
                                "source": "S3 Bucket",
                                "file_format": "parquet",
                            }
                    
                    blob.upload_from_string(file_content, content_type='parquet')
                    
                    load_time = datetime.now(timezone.utc).isoformat()
                    # Display results
                    logger.info(f"{file_name} saved successfully to GCS bucket")
    except PermissionError as e:
        logger.error("Permission error: %s", e)
        raise RuntimeError("Extraction failed: %s", e) from None

    except Exception as e:
        logger.error("Extraction failed: %s",e)
        raise RuntimeError("Extraction failed: %s", e) from None
    

if __name__ == '__main__':
    extract_s3()