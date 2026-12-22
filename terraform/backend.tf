# =============================================================================
# Configures the remote Terraform backend to store and manage the Terraform state file centrally in Google Cloud Storage.
# =============================================================================

terraform {
  backend "gcs" {
    bucket = "cdebite-data-engineering-statefile"
    prefix = "terraform/state"
  }
}