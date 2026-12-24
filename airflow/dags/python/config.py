import os
from dotenv import load_dotenv
from google.cloud import storage, bigquery
from google.oauth2.service_account import Credentials
import gspread

load_dotenv()

# Supabase Credentials

DB_USER = os.getenv('DB_USER')
DB_PASS = os.getenv('DB_PASS')
DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')
DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}" # noqa E501

# Google Credentials

PROJECT_ID = os.getenv('PROJECT_ID')
BUCKET_PATH = os.getenv('gcs_uri')
BUCKET_NAME = os.getenv('BUCKET_NAME')
DATASET_ID = "landing_layer"
PREFIX = "s3/"
CREDENTIALS_FILE=os.getenv('GOOGLE_APPLICATION_CREDENTIALS')

scopes = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/devstorage.read_write',
    'https://www.googleapis.com/auth/cloud-platform'
]

creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=scopes)

client =gspread.authorize(creds)

storage_client = storage.Client(project=PROJECT_ID, credentials=creds)

bucket = storage_client.bucket(os.getenv('INGESTION_BUCKET'))

bigquery_client = bigquery.Client(project=PROJECT_ID,credentials=creds)




# AWS Credentials
aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
aws_region = os.getenv("AWS_DEFAULT_REGION")
aws_bucket_name = os.getenv('S3_BUCKET_NAME')
bucket_name = os.getenv('S3_BUCKET')


