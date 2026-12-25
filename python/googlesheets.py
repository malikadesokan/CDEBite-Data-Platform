"""Extracts data from Googlesheets """
from datetime import datetime,timezone
import logging
import pandas as pd
import config


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)


# Authentication
scopes = config.scopes

creds = config.creds

client = config.client

# Google spreadsheet filename and file id

sheets = {'courier_shifts_incentives':'15HAn2GHQFaTJUp19BlbD8W1-VaLJWFe7F5GgJvzITAw',
             'marketing_campaigns_promos': '1av7hGRY23p6S-Gf0uw6_tsxoPOvvAChHRDP_F5hOxk8',
             'restuarant_commission_contracts': '1ClYzV_DkdjXXHMqaDX1ipemsv0YK2-2vLlILkgfRB0o',
             'support_refunds_disputes' : '15pzVn2WYJZR12yjYOhMElZmfhHE1NtixKTVNVBF5fPg'
}

# Connect to GCS bucket

storage_client = config.storage_client

bucket = config.bucket

# Extract all files and load to GCS bucket
logging.info("Commencing Extraction")

def extract_googlesheets():
    """ Extracts the data from Googlesheets"""
    try:

        for filename,sheet_id in sheets.items():

            sheet = client.open_by_key(sheet_id)

            values_list = sheet.sheet1.get_all_records()

            df = pd.DataFrame(values_list)

            df['source_system'] = 'Google Sheet'
            df['load_time'] = datetime.now(timezone.utc).isoformat()

            parquet_data = df.to_parquet(index=False)

            blob = bucket.blob(
                    f'google_sheets/{filename}.parquet'
                )

            blob.metadata = {
                "load_time": datetime.now(timezone.utc).isoformat(),
                "source": "Google Sheets",
                "file_format": "parquet",
            }

            blob.upload_from_string(parquet_data, content_type='parquet')


    except PermissionError as e:
        print(e)

logging.info('Successfully uploaded all files to GCS')


if __name__ == '__main__':
    extract_googlesheets()
