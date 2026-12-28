# CDEBite Data Platform

## 1. Project Introduction

The CDEBite Data Platform is an end-to-end data engineering project designed to consolidate data from multiple operational sources into a centralised cloud data warehouse.

CDEBite generates data across different systems, including **`Amazon S3, Supabase PostgreSQL and Google Sheets`**. This project establishes an automated pipeline to extract data from these sources, store the extracted files in a Google Cloud Storage (GCS) bucket, load them into BigQuery and transform them into datasets suitable for business intelligence and further analysis.

The platform uses Python for data extraction and loading, Terraform for infrastructure provisioning, Docker for containerisation, Apache Airflow for orchestration and dbt for data transformation. GitHub provides version control, while GitHub Actions automates code-quality checks and container image publishing.

The resulting platform provides a centralised environment for managing operational data and preparing it for reporting and business analysis.

## 2. Project Objectives

The primary objectives of the project are:

1. **Data integration:** Consolidate data from Amazon S3, Supabase PostgreSQL and Google Sheets.
2. **Automation:** Automate data extraction, loading and transformation processes.
3. **Cloud infrastructure:** Provision the required Google Cloud resources using Terraform.
4. **Containerisation:** Package application scripts and dependencies using Docker.
5. **Orchestration:** Use Apache Airflow to coordinate pipeline execution and manage task dependencies.
6. **Data warehousing:** Establish BigQuery as the central analytical environment.
7. **Data transformation:** Implement structured SQL transformations and data quality tests using dbt.
8. **Analytics:** Prepare analytical datasets for BI reporting and business analysis.
9. **Version control and CI/CD:** Manage code changes through GitHub and automate validation and container image publishing using GitHub Actions.

## 3. Business Challenges and Issues

CDEBite's operational data is distributed across multiple systems, making it difficult to consolidate information for reporting and business analysis.

The main challenges addressed by this project include:

| Business challenge | Implemented solution |
|---|---|
| Data distributed across different platforms | Centralised data in GCS and BigQuery. |
| Manual and repetitive data extraction | Developed automated Python extraction scripts. |
| Limited accessibility of consolidated data | Established a centralised analytical warehouse. |
| Inconsistent data formats and structures | Applied standardisation and validation through dbt. |
| Difficulty coordinating data processing activities | Implemented Apache Airflow for orchestration. |
| Inconsistent execution environments | Packaged application dependencies using Docker. |
| Limited visibility into pipeline execution | Used Airflow task monitoring and execution logs. |
| Difficulty maintaining and deploying code changes | Introduced GitHub version control and GitHub Actions. |

## 4. Architecture

### 4.1 Logical Architecture

The logical architecture illustrates how data moves through the platform, from the original source systems to the final analytical environment. this architecture is tools agnostic. The idea is to see how data will move from source to destination before introducing technologies that will facilitate the movement.

![CDEBite Logical Architecture](docs/images/CDEBite-conceptual-architecture.png)
```
The initial sketch can be found in the drawio file.
```

### 4.2 Technical Architecture

The technical architecture shows the technologies that will be explored to facilitate the various stages of the pipeline and how they interact.

![CDEBite Technical Architecture](docs/images/CDEBite-Data-Platform-Architecture.png)
Image generated using AI
### 4.3 Technology Stack

| Area | Technology | Purpose |
|---|---|---|
| Infrastructure as Code | Terraform | Provision Google Cloud resources and manage infrastructure configuration. |
| Data extraction and loading | Python | Extract data from source systems and load files into BigQuery. |
| Data lake | Google Cloud Storage | Store extracted source files before warehouse ingestion. |
| Data warehouse | BigQuery | Centralise data for analytical processing. |
| Transformation | dbt Core | Manage SQL transformations, dependencies and data quality tests. |
| Orchestration | Apache Airflow | Coordinate and monitor pipeline execution. |
| Containerisation | Docker | Package application code and dependencies. |
| Container registry | Google Artifact Registry | Store versioned Docker images. |
| Version control | Git and GitHub | Manage source code and project changes. |
| CI/CD | GitHub Actions | Automate code validation and container image publishing. |
| Business intelligence | Power BI | Connect to analytical datasets for reporting. |
| Architecture and modelling diagrams | draw.io | Design architecture and data models. |

## 5. Data Discovery and Modelling

Before developing the transformation models, the source datasets were reviewed to understand their structures, column definitions, data types, relationships and levels of detail.

Understanding the grain of each dataset was particularly important when determining relationships and joining tables, helping to prevent unintended row multiplication.

### 5.1 Source Data Model

The initial data model represents the relationships identified across the source datasets during data discovery.

![CDEBite Source Data Model](docs/images/CDEBite-modelling.png)

### 5.2 Mart Layer Dimensional Model

The final analytical model organises data into fact and dimension tables to support reporting and business analysis.

![CDEBite Mart Dimensional Model](docs/images/marts-dimensional-model.png)

## 6. Project Structure

The repository separates infrastructure, extraction, orchestration, transformation and deployment responsibilities.

```text
CDEBite-Data-Platform/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── airflow/
│   ├── dags/
│   │   ├── python/
│   │   │   ├── config.py
│   │   │   ├── extract.py
│   │   │   ├── load.py
│   │   │   ├── validation.py
│   │   │   └── ...
│   │   └── orchestrate.py
│   ├── Dockerfile
│   └── docker-compose.yaml
│
├── cdebite-platform/
│   ├── macros/
│   ├── models/
│   │   ├── staging/
│   │   │   ├── stg_orders.sql
│   │   │   └── ...
│   │   ├── intermediate/
│   │   │   ├── int_orders.sql
│   │   │   └── ...
│   │   └── marts/
│   │       ├── dim/
│   │       └── fact/
│   │           ├── miscellaneous/
│   │           ├── operations/
│   │           └── performance/
│   ├── dbt_project.yml
│   ├── profiles.yml
│   └── README.md
│
├── docs/
│   └── images/
│
├── python/
│   ├── extract/
│   │   └── ...
│   ├── load/
│   │   └── ...
│   ├── config.py
│   ├── full_extract.py
│   └── full_load.py
│
├── terraform/
│   └── ...
│
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── draw.io
└── README.md
```

### Directory descriptions

| Directory | Responsibility |
|---|---|
| `.github/workflows` | Contains the GitHub Actions workflow for automated checks and image publishing. |
| `airflow` | Contains the Airflow DAG, orchestration scripts, Dockerfile and Docker Compose configuration. |
| `cdebite-platform` | Contains dbt macros, staging, intermediate and mart models. |
| `docs/images` | Stores architecture and data modelling diagrams. |
| `python` | Contains individual python scripts for the source systems to extract data from source, save in GCS bucket and load to BigQuery. |
| `terraform` | Contains infrastructure provisioning configurations. |

The root-level Dockerfile is used to build the application image for publishing to Google Artifact Registry, while the Airflow Dockerfile defines the custom Airflow execution environment.

## 7. Pipeline Workflow

The pipeline follows an ELT approach, where source data is extracted and loaded into the warehouse before analytical transformations are applied.

The main workflow consists of the following stages:

1. **Data extraction:** Python scripts extract data from Amazon S3, Supabase PostgreSQL and Google Sheets.
2. **Cloud storage:** Extracted files are transferred to their respective directories within a GCS bucket. All files stored in GCS are in Parquet format.
3. **Warehouse ingestion:** Python loading scripts retrieve the files from GCS and load them into BigQuery's `landing_layer`.
4. **Staging:** dbt standardises column names, data types and structures, and performs initial validation.
5. **Intermediate transformations:** Related datasets are joined and prepared for analytical modelling.
6. **Mart development:** dbt creates fact and dimension tables in the `mart_layer`.
7. **Data quality:** dbt tests validate the resulting models.
8. **Orchestration:** Airflow coordinates the extraction, loading and transformation tasks, manages dependencies and records execution logs.
9. **Reporting:** BI tools can connect to the mart layer for business intelligence and reporting.

### BigQuery Dataset Structure

The warehouse is organised into four datasets:

| Dataset | Responsibility |
|---|---|
| `landing_layer` | Stores data ingested from GCS. |
| `staging_layer` | Handles initial cleaning, validation and standardisation. |
| `intermediate_layer` | Contains joins and reusable business transformations. |
| `mart_layer` | Contains analytics-ready fact and dimension tables. |

## 8. Project Setup: From Start to Finish

The following steps outline how to set up the project, provision the infrastructure, configure the application and run the pipeline.

### 8.1 Prerequisites

Ensure the following are installed or available:

- Git
- Python
- Docker and Docker Compose
- Google Cloud CLI (`gcloud`)
- Terraform
- A Google Cloud account with appropriate permissions
- A Google Cloud project

You will also need access to the Amazon S3 bucket, Supabase database and Google Sheets used by the project.

### 8.2 Initialise the Repository

Clone the repository:

```bash
git clone <REPOSITORY_URL>

cd CDEBite-Data-Platform
```

Create the project environment and install the required Python dependencies:

```bash
python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

On Windows PowerShell, activate the environment using:

```powershell
.venv\Scripts\Activate.ps1
```

### 8.3 Configure Google Cloud

Authenticate with Google Cloud:

```bash
gcloud auth login

gcloud config set project <GCP_PROJECT_ID>

gcloud auth application-default login
```

Configure the required project, region and authentication settings.

Create or configure the appropriate service account with the permissions required for GCS, BigQuery and infrastructure provisioning.

### 8.4 Provision Infrastructure Using Terraform

Terraform is used to provision the required cloud resources, including:

- Google Cloud Storage bucket.
- BigQuery datasets.
- Required IAM permissions.

The Terraform state file is stored remotely in a GCS bucket rather than being maintained solely on the local machine.

Before initialising Terraform, create the state bucket and configure the GCS backend in the relevant backend configuration.

Initialise Terraform:

```bash
cd terraform

terraform init
```

Format and validate the configuration:

```bash
terraform fmt

terraform validate
```

Review the resources Terraform intends to create:

```bash
terraform plan
```

Apply the configuration:

```bash
terraform apply
```

Review the proposed changes before confirming the deployment.

Return to the repository root:

```bash
cd ..
```

### 8.5 Configure Python Extraction and Loading Scripts

Configure the environment variables required by the Python scripts.

Create a local environment file:

```bash
cp .env.example .env
```

Populate the required variables, including the relevant GCP, AWS and Supabase connection details.

Ensure that the Google Sheets credentials and other authentication details are available to the scripts.

Test the individual extraction scripts before running the combined extraction process.

The individual scripts are organised within `python/extract` and `python/load`.

Run the combined extraction and loading scripts after confirming that the individual processes work correctly:

```bash
python python/full_extract.py

python python/full_load.py
```

Confirm that the extracted files are available in GCS and the expected tables have been created in BigQuery.

### 8.6 Configure dbt

Install the BigQuery adapter if it is not already included in the project dependencies:

```bash
pip install dbt-bigquery
```

Configure the dbt project and its profile to reference the correct GCP project, authentication method, location and datasets.

Check the connection:

```bash
dbt debug
```

Install project dependencies:

```bash
dbt deps
```

Compile the models:

```bash
dbt compile
```

Build the transformation models and execute the configured tests:

```bash
dbt build
```
Build documentation for your dbt project, including model descriptions, column metadata, dependencies and lineage, creating a browasable documentation site

```bash
dbt docs generate
```

Ensure the model configurations correctly map staging, intermediate and mart models to their respective BigQuery datasets.

### 8.7 Apache Airflow Orchestration

Apache Airflow is used to orchestrate the end-to-end pipeline through a Directed Acyclic Graph (DAG). The DAG coordinates the extraction, validation, loading and transformation tasks, ensuring that each stage runs according to its dependencies.

**DAG workflow**

The pipeline follows the sequence below:

1. Extract data from source.
2. Validate the extraction result.
3. Load the extracted Parquet files from GCS into BigQuery.
4. Validate the loading task before proceeding.
5. Execute `dbt debug` to check connections.
6. Execute `dbt build` to run models and validate the test.
7. Send a pipeline success notification once all tasks complete successfully.

The same validation and failure-handling approach is applied across the different pipeline stages.

**Simplified DAG structure**

```text
Start
  |
  v
Extract data
  |
  v
Validate data extraction
  |
  +---- Failure ----> Send Failure Notification
  |
 Success
  |
  v
Load Data into BigQuery
  |
  v
Validate Loading
  |
  +---- Failure ----> Send Failure Notification
  |
 Success
  |
  v
dbt Debug
  |
  v
dbt Build
  |
  +---- Failure ----> Send Failure Notification
  |
 Success
  |
  v
Send Success Notification
  |
  v
Complete
```

**Running the Airflow environment**

Navigate to the Airflow directory:

```bash
cd airflow
```

Build the custom Airflow image and start the services:

```bash
docker compose build
docker compose up -d
```

Verify the running containers:

```bash
docker compose ps
```

Access the Airflow web interface using the configured host and port.

**Running the DAG**

1. Locate the pipeline DAG in the Airflow interface.
2. Enable the DAG if it is paused.
3. Trigger a manual run.
4. Monitor task execution through the Grid or Graph view.
5. Inspect individual task logs where a task fails.
6. Confirm that the pipeline completes and the appropriate notification is sent.

**DAG Runs**
![CDEBite Dag Run](docs/images/airflow-run.png)

**Orchestration Graph**
![CDEBite Dag Run](docs/images/cdebite-orchestration-graph.png)


To inspect Airflow logs from the terminal:

```bash
docker compose logs -f
```

To stop the Airflow environment:

```bash
docker compose down
```

## 9. Docker Image Build and Publishing

This section covers the separate application Docker image built using the root-level `Dockerfile`. The image is published to Google Artifact Registry and is separate from the custom Airflow image used for orchestration.

### 9.1 Build the Application Image

From the project root, build the Docker image:

```bash
docker build -t cdebite-platform:latest .
```

### 9.2 Authenticate with Google Artifact Registry

Configure Docker authentication for the Google Cloud region:

```bash
gcloud auth configure-docker <REGION>-docker.pkg.dev
```

### 9.3 Tag the Image

Tag the image using the Artifact Registry repository details:

```bash
docker tag cdebite-platform:latest \
<REGION>-docker.pkg.dev/<PROJECT_ID>/<REPOSITORY>/cdebite-platform:latest
```

### 9.4 Push the Image to Artifact Registry

Push the tagged image to Google Artifact Registry:

```bash
docker push \
<REGION>-docker.pkg.dev/<PROJECT_ID>/<REPOSITORY>/cdebite-platform:latest
```

![Docker Image in Google Artifact Registry](docs/images/dockerfile-in-artifact-registry.png)

### 9.5 GitHub Actions Integration

GitHub Actions is used to automate the configured CI checks and Docker image publishing process.

The workflow can be extended to build and publish updated images when changes are pushed to the relevant repository branch.

*Note: Publishing an image to Artifact Registry does not automatically deploy it to the Airflow environment. Deployment requires a separate configuration.*

---

## 10. Challenges Encountered

The following challenges were encountered during implementation:

| Area | Challenge | Resolution / Learning |
|---|---|---|
| Data integration | Differences in data types across source systems | Standardised relevant data types before loading and transformation. |
| Google Cloud | Authentication, permissions and OAuth scope issues | Reviewed service account permissions and the required API scopes. |
| Docker | Dependency and environment configuration across containers | Used custom Docker images and configured the required dependencies. |
| Airflow | Python script import and file path issues | Reviewed volume mappings and Python paths within the containers. |
| dbt | Model configuration and BigQuery dataset mapping | Aligned dbt model configurations with the intended warehouse layers. |

### Lessons Learnt

Some of the key lessons from the project include:

- Understanding source data structures and relationships before developing the ingestion process.
- Separating extraction, loading, transformation and reporting responsibilities.
- Ensuring dependencies and credentials are available within the relevant container environment.
- Testing individual pipeline components before integrating them into the orchestration workflow.
- Using infrastructure as code and version control to manage project configurations.
- Understanding the importance of data types and consistency when moving data between different systems.

---

## 11. Next Steps

The following improvements will be considered as the platform develops:

### Data Engineering

- **Incremental ingestion:** The datasets used in this project are relatively small and static; therefore, a full-load approach was adopted during implementation. Incremental loading will be explored as a future improvement to process only new or modified records where source metadata supports it.
- **Change Data Capture (CDC):** Explore CDC for Supabase PostgreSQL to capture database changes and support more efficient data ingestion.
- **Slowly Changing Dimensions (SCD):** Preserve historical changes to selected dimension attributes where business requirements justify it.

### Data Quality and Monitoring

- **Data freshness and quality:** Introduce freshness checks, source-to-target reconciliation, accepted-value and relationship tests, and operational thresholds.
- **Observability:** Introduce structured logging, metrics, alerting and a clearer pipeline execution audit trail.

### Deployment and Infrastructure

- **Deployment automation:** Extend image publishing into deployment to a managed or self-hosted Airflow runtime.
- **Environment separation:** Establish isolated development, test and production configurations and datasets.
- **Resilience:** Introduce idempotency controls, backfills and recovery procedures to improve pipeline reliability.

---

## 12. Acknowledgements

This project was developed as part of my practical learning and development in data engineering. It provided the opportunity to apply concepts across cloud infrastructure, data ingestion, orchestration, data transformation, containerisation and CI/CD in an end-to-end data platform.