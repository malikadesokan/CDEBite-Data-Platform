
variable "project_id" {
  description = "Google Cloud project ID"
  type        = string
}

variable "region" {
  description = "Default GCP region"
  type        = string
  default     = "europe-west2"
}

variable "bucket_location" {
  description = "Bucket location"
  type        = string
  default     = "EU"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "prod"
}

variable "project_name" {
  description = "Description of project"
  type        = string
  default     = "CDEBite Data Platform"
}

variable "team" {
  description = "Description of project"
  type        = string
  default     = "data-engineering"
}