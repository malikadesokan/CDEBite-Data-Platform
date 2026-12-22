import pandas as pd
from datetime import datetime,timezone
import config
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(filename='./extraction_logs.log', format='%(asctime)s | %(levelname)s | %(name)s | %(message)s',level=logging.INFO)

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
def extract():
    try:

        for filename,sheet_id in sheets.items():

            logger.info(f'Extracting {filename}')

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

            logger.info(f'Successfully uploaded {filename} to GCS')
    except Exception as e:
        logger.error(e)



if __name__ == '__main__':
    extract()


