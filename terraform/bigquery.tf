# ============================================================================
# Creates the four BigQuery datasets representing the landing, staging, intermediate, and mart layers of the data warehouse architecture.
# ============================================================================

# ===============================================
#   Create Datasets (Schemas)
# ===============================================

# ============================================================================
# Landing layer: Stores raw data ingested from source systems with no transformations.
# ============================================================================

resource "google_bigquery_dataset" "landing_layer" {
  dataset_id                 = "landing_layer"
  friendly_name              = "landing"
  description                = "This dataset is the landing layer for the pipeline"
  location                   = var.region
  delete_contents_on_destroy = true

  labels = {
    team = var.team
  }

}

# ============================================================================
# Staging layer: Performs initial data cleaning, validation, and standardisation.
# ============================================================================

resource "google_bigquery_dataset" "staging_layer" {
  dataset_id                 = "staging_layer"
  friendly_name              = "staging"
  description                = "This dataset is the staging layer for the pipeline"
  location                   = var.region
  delete_contents_on_destroy = true

  labels = {
    team = var.team
  }

}

# ============================================================================
# Intermediate layer: Handles business logic, transformations, and joins across datasets.
# ============================================================================

resource "google_bigquery_dataset" "intermediate_layer" {
  dataset_id                 = "intermediate_layer"
  friendly_name              = "intermediate"
  description                = "This dataset is the intermediate layer for the pipeline"
  location                   = var.region
  delete_contents_on_destroy = true

  labels = {
    team = var.team
  }

}

# ============================================================================
# Mart layer: Stores analytics-ready, curated data for reporting and business intelligence.
# ============================================================================

resource "google_bigquery_dataset" "mart_layer" {
  dataset_id                 = "mart_layer"
  friendly_name              = "mart"
  description                = "This dataset is the mart layer for the pipeline"
  location                   = var.region
  delete_contents_on_destroy = true

  labels = {
    team = var.team
  }

}