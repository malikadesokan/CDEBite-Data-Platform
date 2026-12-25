"""Extracts data from Google Sheets."""

import logging
import pandas as pd
from python import config


logging.basicConfig(level=logging.INFO)

sheets = {
    "courier_shifts_incentives": "15HAn2GHQFaTJUp19BlbD8W1-VaLJWFe7F5GgJvzITAw",
    "marketing_campaigns_promos": "1av7hGRY23p6S-Gf0uw6_tsxoPOvvAChHRDP_F5hOxk8",
    "restuarant_commission_contracts": "1ClYzV_DkdjXXHMqaDX1ipemsv0YK2-2vLlILkgfRB0o",
    "support_refunds_disputes": "15pzVn2WYJZR12yjYOhMElZmfhHE1NtixKTVNVBF5fPg"
}

def extract_googlesheets():
    """Extract Google Sheets and save as Parquet in GCS."""

    for filename, sheet_id in sheets.items():
        try:
            df = pd.DataFrame(
                config.client.open_by_key(sheet_id).sheet1.get_all_records()
            )

            df["source_system"] = "Google Sheet"
            df["load_time"] = pd.Timestamp.now(tz="UTC")

            blob = config.bucket.blob(
                f"google_sheets/{filename}.parquet"
            )

            blob.upload_from_string(
                df.to_parquet(index=False),
                content_type="application/octet-stream"
            )

            logging.info("Uploaded %s successfully", filename)

        except Exception as e:
            logging.exception("Failed to extract %s: %s", filename, e)
            raise

if __name__ == "__main__":
    extract_googlesheets()
