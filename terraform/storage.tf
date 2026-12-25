# ====================================================
# Creates a Google Cloud Storage bucket to store raw data extracted from the project's source systems.
# ====================================================



resource "google_storage_bucket" "cdebite_bucket" {
  name          = "cdebite-ingestion-bucket"
  location      = var.region
  force_destroy = true
  storage_class = "STANDARD"




  labels = {
    project     = var.project_name
    environment = var.environment
    owner       = var.team
    managed_by  = "terraform"

  }

  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"

  versioning {
    enabled = true
  }

  lifecycle_rule {
    condition {
      num_newer_versions = 5
      with_state         = "ARCHIVED"
    }
    action {
      type = "Delete"
    }
  }
}

# Google Sheets: Creates a bucket object to organise and store data extracted from Google Sheets.
resource "google_storage_bucket_object" "google_sheets" {
  name    = "google_sheets/"
  content = " "
  bucket  = google_storage_bucket.cdebite_bucket.name
}

# S3 Bucket: Creates a bucket object to organise and store data extracted from Amazon S3.
resource "google_storage_bucket_object" "s3_bucket" {
  name    = "s3/"
  content = " "
  bucket  = google_storage_bucket.cdebite_bucket.name
}

# Supabase Postgres: Creates a bucket object to organise and store data extracted from the Supabase PostgreSQL database.
resource "google_storage_bucket_object" "supabase_postgres" {
  name    = "supabase/"
  content = " "
  bucket  = google_storage_bucket.cdebite_bucket.name
}
