# ========================================================
# Enables the required Google Cloud APIs for provisioning and managing project resources through Terraform.
# ========================================================

# enable cloud api
resource "google_project_service" "apis" {
  for_each = toset([
    "storage.googleapis.com",
    "bigquery.googleapis.com",
    "sheets.googleapis.com"
  ])

  service = each.value

  disable_on_destroy = false
}