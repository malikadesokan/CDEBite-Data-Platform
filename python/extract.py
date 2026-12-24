import logging
from googlesheets import extract_googlesheets
from supabase import extract_supabase
from s3 import extract_s3


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    filename=f"extraction.log"
)

logger = logging.getLogger(__name__)


def full_extract():

    extracts = {
        "Google Sheets": extract_googlesheets,
        "Supabase Postgres": extract_supabase,
        "S3": extract_s3,
    }

    for source, extract in extracts.items():
        try:
            logger.info("Starting extraction from %s", source)
            extract()
            logger.info("Successfully extracted data from %s", source)

        except Exception:
            logger.exception("Extraction failed for %s", source)
            raise

    logger.info("All data extraction processes completed successfully.")
    return

if __name__ == "__main__":
    full_extract()