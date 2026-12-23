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

PROJECT_ID = os.getenv('PROJECT_ID')
BUCKET_PATH = os.getenv('gcs_uri')
BUCKET_NAME = "cdebite-ingestion-bucket"
DATASET_ID = "landing_layer"
PREFIX = "s3/"
bucket_name = 'cde-capstone-project'



DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}" # noqa E501

# AWS Credentials
aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
aws_region = os.getenv("AWS_DEFAULT_REGION")
aws_bucket_name = os.getenv('S3_BUCKET_NAME')


# Google Sheets Authentication

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")

scopes = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/devstorage.read_write',
    'https://www.googleapis.com/auth/cloud-platform'
]

creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=scopes)

client =gspread.authorize(creds)


# GSC Bucket
storage_client = storage.Client(project=PROJECT_ID, credentials=creds)

bucket = storage_client.bucket('cdebite-ingestion-bucket')

bigquery_client = bigquery.Client(project=PROJECT_ID,credentials=creds)