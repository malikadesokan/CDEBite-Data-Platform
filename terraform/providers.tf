# ==============================================
# Configures the Google Cloud provider, including project, region, and authentication settings for Terraform resource provisioning.
# ==============================================

terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "7.34.0"
    }
  }

}

provider "google" {
  # Configuration details
  project = var.project_id
  region  = var.region

}