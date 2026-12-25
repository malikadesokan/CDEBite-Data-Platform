"""Loads data into BigQuery"""
import logging
from s3_to_bq import load_s3_to_bq
from sheets_to_bq import load_googlesheets_to_bq
from supabase_to_bq import load_supabase_to_bq


logging.basicConfig(
    level=logging.INFO,
    filename="load.log",
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

logger = logging.getLogger(__name__)

def full_load():
    """Loads all the data from the 3 sources into BigQuery"""

    loader = {
        "Google Sheets": load_googlesheets_to_bq,
        "Supabase Poostgres" : load_supabase_to_bq,
        "s3" : load_s3_to_bq
    }

    for source, load in loader.items():
        try:
            logger.info("Starting Loading to BigQuery from %s", source)
            load()
            logger.info("Successfully loaded data to BigQuery from %s", source)

        except Exception:
            logger.exception("Extraction failed for %s", source)
            raise

    logger.info("Data loaded successfully into BigQuery from all sources")


if __name__ == "__main__":
    full_load()
