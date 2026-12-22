# =================================================================================================================================
# Defines local variables for user email groups and dataset access, supporting role-based access control across the data warehouse.
# Admin: Lists users with administrative access to project resources.
# Data Engineers: Lists users responsible for data ingestion, pipeline development, and transformation.
# Analytics Datasets: Defines the datasets accessible to analytics users, currently restricted to the mart layer.
# =================================================================================================================================


locals {

  admins = [
    "admin@gmail.com"
  ]
  # Data Engineering team
  engineers = [
    "engineer@example.com"
  ]


  # Datasets accessible to the BI team
  clean_datasets = [
    "gold_layer"
  ]

}
