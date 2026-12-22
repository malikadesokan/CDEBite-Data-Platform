# ======================================================================
# Creates a dedicated service account for authenticating and managing data pipeline operations within Google Cloud.
# ======================================================================


resource "google_service_account" "data_pipeline" {
  account_id   = "cde-data-pipeline"
  display_name = "CDE Data Ingestion Pipeline"

  description = "Authenticates Python scripts for data ingestion into GCS"
}