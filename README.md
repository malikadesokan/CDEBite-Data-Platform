# CDEBite Data Engineering Platform

> **Project status:** In Development  
> **Project type:** End-to-end Data Engineering / Analytics Engineering  
> **Cloud Platform:** Google Cloud Platform (GCP)  
> **Orchestration:** Apache Airflow  
> **Transformation:** dbt  
> **Containerisation:** Docker  
> **Languages:** Python, SQL  
> **Analytics:** BigQuery, Power BI

---

## 1. Project Overview

### Project Brief

This project focuses on designing and implementing an end-to-end data engineering platform for a food delivery business.

The platform integrates data from multiple operational sources, including Amazon S3, Supabase (PostgreSQL) and Google Sheets, into a centralised cloud data warehouse.

The solution is designed to automate data extraction, ingestion, storage, transformation and preparation for downstream analytics and business intelligence.

The project adopts a modular architecture, using Python for data extraction, Docker for containerisation, Apache Airflow for workflow orchestration, Google Cloud Storage for data storage, BigQuery for warehousing and dbt for data transformation.

The ultimate objective is to establish a reliable, scalable and maintainable data platform that supports operational reporting, business performance monitoring and data-driven decision-making.

### Business Context

Food delivery businesses generate data across multiple operational functions, including:

- Customer acquisition and engagement.
- Order management and fulfilment.
- Restaurant performance.
- Courier operations and delivery performance.
- Payments and financial transactions.
- Marketing campaigns and promotional activities.
- Customer support and satisfaction.

When these datasets are distributed across different systems, extracting meaningful business insights becomes challenging.

This project aims to address these challenges by consolidating operational data into a centralised analytical environment.

---

## 2. Project Objectives

The primary objectives are:

1. **Data integration:** Consolidate data from multiple operational sources into a centralised platform.
2. **Automation:** Automate data extraction, ingestion and transformation workflows.
3. **Containerisation:** Package Python extraction scripts and their dependencies using Docker to improve portability and consistency.
4. **Orchestration:** Implement Apache Airflow to manage dependencies, execution schedules, retries and monitoring.
5. **Cloud storage:** Use Google Cloud Storage as the central landing location for extracted files.
6. **Data warehousing:** Implement BigQuery as the central analytical warehouse.
7. **Data transformation:** Use dbt to implement modular SQL transformations, data modelling and data quality tests.
8. **Analytics enablement:** Produce analytics-ready datasets for downstream reporting and Power BI dashboards.
9. **Maintainability:** Establish a modular, reusable and version-controlled codebase.
10. **Scalability:** Design the platform to accommodate additional data sources and increasing data volumes.

---

## 3. Challenges Addressed

The project is designed to address the following operational and technical challenges.

| Challenge | Proposed solution |
|---|---|
| Data distributed across multiple systems | Centralised ingestion into GCS and BigQuery |
| Manual and repetitive extraction processes | Automated Python extraction scripts |
| Inconsistent execution environments | Docker containerisation |
| Lack of centralised workflow management | Apache Airflow orchestration |
| Data quality and consistency issues | dbt transformations and tests |
| Difficulty managing dependencies | Airflow task dependencies and dbt model dependencies |
| Limited accessibility of analytical data | BigQuery and Power BI integration |
| Maintainability of scripts | Modular Python project structure and Git version control |

*These are the challenges the platform is designed to address; actual business impact will be evaluated as implementation progresses.*

---

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction and ingestion |
| Amazon S3 | Source data platform |
| Supabase / PostgreSQL | Relational data source |
| Google Sheets | Operational data source |
| Google Cloud Storage | Centralised file storage |
| BigQuery | Cloud data warehouse |
| dbt Core | Data transformation and testing |
| Apache Airflow | Workflow orchestration |
| Docker | Containerisation |
| Docker Compose | Multi-container management |
| Git / GitHub | Version control and collaboration |
| Power BI | Business intelligence and reporting |
| Terraform | Infrastructure provisioning (planned / optional) |
| GitHub Actions | CI/CD automation (planned) |

---

## 5. Solution Architecture

### High-Level Architecture

```mermaid
flowchart TD
    A[Amazon S3] --> D[Python Extraction Scripts]
    B[Supabase / PostgreSQL] --> D
    C[Google Sheets] --> D

    D --> E[Google Cloud Storage]

    E --> F[BigQuery Landing Layer]

    F --> G[dbt Transformations]

    G --> H[Staging Layer]
    H --> I[Intermediate Layer]
    I --> J[Mart Layer]

    J --> K[Power BI Dashboards]

    L[Apache Airflow] -. Orchestrates .-> D
    L -. Orchestrates .-> F
    L -. Orchestrates .-> G
```

### Architecture Components

**1. Data Sources**

The platform currently integrates three data sources:

- Amazon S3.
- Supabase (PostgreSQL).
- Google Sheets.

**2. Data Extraction**

Python scripts are developed independently for each source. Their responsibilities include connecting to the respective systems, extracting datasets and transferring the extracted files into Google Cloud Storage.

**3. Cloud Storage**

Google Cloud Storage acts as the central storage location for extracted data before it is loaded into BigQuery.

**4. Data Warehouse**

BigQuery provides the central analytical environment. Data is organised into four logical layers:

| Layer | Responsibility |
|---|---|
| Landing | Raw ingested data |
| Staging | Initial cleaning, validation and standardisation |
| Intermediate | Business logic, joins and reusable transformations |
| Mart | Analytics-ready fact and dimension tables |

**5. Data Transformation**

dbt is responsible for SQL-based transformations, model dependencies, documentation and data quality testing.

**6. Orchestration**

Apache Airflow coordinates the execution of extraction, loading and transformation tasks.

**7. Reporting**

Power BI connects to the mart layer to support reporting and business performance analysis.

---

## 6. Project Repository Structure

The repository is organised to separate extraction logic, orchestration, transformation and infrastructure configuration.

```text
cdebite-platform/
│
├── airflow/
│   ├── dags/
│   │   └── food_delivery_dag.py
│   ├── config/
│   ├── logs/
│   ├── plugins/
│   └── docker-compose.yaml
│
├── python_scripts/
│   ├── s3.py
│   ├── supabase.py
│   ├── googlesheets.py
│   ├── config.py
│   └── ...
│
├── dbt/
│   └── cdebite_platform/
│       ├── models/
│       │   ├── staging/
│       │   ├── intermediate/
│       │   └── marts/
│       ├── macros/
│       ├── tests/
│       ├── dbt_project.yml
│       └── profiles.yml
│
├── terraform/
│   └── ...
│
├── Dockerfile
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*Note: This is the proposed documentation structure. Update it to reflect the actual repository layout as the project evolves.*

---

## 7. Implementation and Setup

This section documents the steps taken to build the platform.

### Phase 1: Project Initialisation

- Created the GitHub repository.
- Established the initial project directory structure.
- Identified the data sources and extraction requirements.
- Selected the technology stack.
- Configured the Python development environment.
- Established dependency management.

**Key considerations:**
- Separation of concerns.
- Reusable functions.
- Environment configuration.
- Version control.

### Phase 2: Python Data Extraction

Developed independent Python scripts to extract data from the three sources.

**S3 extraction**
- Configure AWS credentials.
- Establish connection to Amazon S3.
- Identify and retrieve relevant files.
- Transfer extracted data to GCS.

**Supabase extraction**
- Establish PostgreSQL connection.
- Extract relevant tables.
- Export datasets.
- Transfer extracted data to GCS.

**Google Sheets extraction**
- Configure Google service account credentials.
- Authenticate with the Google Sheets API.
- Extract spreadsheet data.
- Transfer extracted data to GCS.

### Phase 3: Cloud Storage and BigQuery

- Created the GCS bucket.
- Established the required storage structure.
- Configured service account authentication.
- Implemented Python loading scripts.
- Created the BigQuery datasets.
- Implemented data loading from GCS into BigQuery.

**BigQuery dataset structure:**

```text
GCP Project
│
├── landing_layer
├── staging_layer
├── intermediate_layer
└── mart_layer
```

### Phase 4: Containerisation with Docker

Docker was introduced to package the Python scripts and their dependencies into a consistent execution environment.

Implementation steps:

1. Created a Dockerfile.
2. Selected an appropriate Python base image.
3. Installed project dependencies.
4. Configured environment variables.
5. Configured access to credentials.
6. Built the Docker image.
7. Tested script execution inside the container.

**Key learning:** Containerisation ensures that the scripts can execute in a controlled environment without depending on locally installed packages or machine-specific configurations.

### Phase 5: Apache Airflow Orchestration

Apache Airflow was introduced to automate and manage the execution of the data pipeline.

Implementation steps:

1. Created the Airflow project directory.
2. Configured Docker Compose.
3. Set up the Airflow services and metadata database.
4. Configured shared volumes for DAGs, logs, plugins and configuration.
5. Mounted the Python scripts directory into the Airflow environment.
6. Configured service account credentials.
7. Created a DAG to coordinate extraction and loading tasks.
8. Integrated Python scripts into Airflow.
9. Introduced task dependencies and retry configurations.
10. Tested task execution through the Airflow interface.

**Current orchestration objective:**

```text
Start
  |
  v
Extract S3
  |
  v
Extract Supabase
  |
  v
Extract Google Sheets
  |
  v
Load data into BigQuery
  |
  v
Execute dbt transformations
  |
  v
Complete
```

*Update this workflow to reflect the final DAG dependencies and whether extraction tasks execute sequentially or in parallel.*

### Phase 6: dbt Integration

dbt was introduced to manage the transformation layer within BigQuery.

Implementation steps:

1. Installed dbt Core and the BigQuery adapter.
2. Initialised the dbt project.
3. Configured `dbt_project.yml`.
4. Configured `profiles.yml`.
5. Established BigQuery authentication.
6. Defined source tables.
7. Created staging models.
8. Developed intermediate models.
9. Developed analytical mart models.
10. Configured data quality tests.
11. Integrated dbt commands into Airflow using BashOperator.

**Commands used:**

```bash
dbt debug

dbt deps

dbt compile

dbt build
```

**Airflow integration example:**

```python
dbt_build = BashOperator(
    task_id="dbt_build",
    bash_command="""
        dbt build \
            --project-dir /opt/airflow/cdebite-platform \
            --profiles-dir /opt/airflow/cdebite-platform \
            --target prod
    """
)
```

*The dbt integration is currently being tested. Successful project loading and BigQuery connection have been established, while model execution and dataset configuration require further validation.*

### Phase 7: Business Intelligence

This phase will focus on connecting Power BI to the BigQuery mart layer.

Activities:

- Establish BigQuery connectivity.
- Identify analytical requirements.
- Develop fact and dimension models.
- Define business KPIs.
- Develop dashboard layouts.
- Validate reporting metrics against source data.

---

## 8. Challenges Encountered and Resolutions

This section records technical issues encountered during implementation, their root causes and the solutions applied.

| Area | Challenge | Resolution / Current status |
|---|---|---|
| Docker | Dependency and image configuration issues | Custom Airflow image introduced |
| Docker | File permissions and directory ownership | Investigated container user and volume ownership |
| Airflow | Python script import and path issues | Configured script directory mounting and Python paths |
| Airflow | Credential file not found | Configured credential file path within the container |
| Airflow | Worker environment variables unavailable | Investigating `.env` and Docker Compose environment inheritance |
| dbt | dbt executable unavailable in Airflow | Installed dbt BigQuery adapter in custom image |
| dbt | Invalid project naming convention | Changed project identifier to use underscores |
| dbt | BigQuery dataset not found | Investigating dataset existence, project ID and location |
| dbt | Unused configuration paths | Aligning model configuration paths with project name |
| dbt | Incorrect destination dataset naming | Reviewing schema configuration and `generate_schema_name` macro |

### Lessons Learnt

Some of the key lessons from implementation include:

- Installing dependencies locally does not make them available inside Docker containers.
- Docker volume mounting and environment variable injection are two different concepts.
- Airflow tasks execute within their assigned execution environment, not necessarily the local development environment.
- Credentials and file paths must be accessible from within the container.
- dbt project names and configuration paths must follow dbt naming conventions.
- A successful database connection does not guarantee that source datasets and transformation models are correctly configured.
- Separating infrastructure, ingestion, orchestration and transformation responsibilities makes troubleshooting easier.

---

## 9. Current Project Status

| Component | Status | Notes |
|---|---|---|
| Python extraction scripts | Implemented | Three source integrations |
| GCS integration | Implemented | Extraction outputs transferred to GCS |
| BigQuery datasets | Provisioned | Four logical layers |
| Docker | Implemented | Custom Airflow image |
| Airflow | Implemented | Docker-based orchestration |
| Airflow DAG | In development | Extraction, loading and dbt integration |
| dbt | In development | Project and connection checks working; model execution errors remain |
| Data quality tests | Configured | Execution validation ongoing |
| Power BI | Pending | Dashboard development |
| CI/CD | Planned | GitHub Actions |
| Infrastructure as Code | To be expanded | Terraform automation |

---

## 10. Areas for Improvement

The following improvements will be considered as the platform matures.

### Data Engineering

- Implement incremental data loading.
- Introduce CDC where appropriate.
- Implement idempotent ingestion processes.
- Introduce schema evolution handling.
- Improve error handling and logging.
- Implement data freshness checks.
- Establish data lineage and documentation.

### Orchestration

- Improve DAG modularity.
- Introduce task groups.
- Implement appropriate parallel execution.
- Configure alerting and failure notifications.
- Improve retry strategies.
- Implement backfill and recovery procedures.

### dbt and Data Modelling

- Complete the four-layer data architecture.
- Implement consistent naming conventions.
- Introduce reusable macros.
- Improve data quality testing.
- Implement incremental models where appropriate.
- Generate dbt documentation.
- Introduce separate development and production environments when justified.

### DevOps and Deployment

- Implement GitHub Actions for CI/CD.
- Introduce automated linting and code quality checks.
- Build and push Docker images to a cloud container registry.
- Introduce image versioning.
- Automate infrastructure provisioning using Terraform.
- Improve secrets management.
- Introduce automated deployment processes.

### Monitoring and Observability

- Centralise pipeline logs.
- Implement pipeline execution monitoring.
- Track data ingestion failures.
- Monitor transformation execution.
- Introduce data quality and freshness reporting.

---

## 11. Project Review and Reflections

This section will provide an overall assessment of the project once the implementation is complete.

Areas to evaluate:

**Architecture and design**
- Was the selected architecture appropriate?
- Were responsibilities separated effectively?
- Can the platform accommodate additional data sources?

**Automation**
- How much manual intervention has been eliminated?
- Are pipelines reliable and repeatable?
- How effectively does Airflow manage dependencies?

**Data quality**
- Are transformations producing consistent results?
- Are data quality tests sufficient?
- Are analytical outputs accurate?

**Maintainability**
- Is the code modular and reusable?
- Is the deployment process repeatable?
- Can another engineer understand and maintain the platform?

**Performance and cost**
- What are the pipeline execution times?
- Are BigQuery queries optimised?
- Are cloud resources being used efficiently?

### Personal Learning and Development

This project provides practical experience in transitioning from traditional data analysis towards data engineering.

Key learning areas include:

- Building automated ETL/ELT pipelines.
- Working with cloud-based data infrastructure.
- Containerising Python applications.
- Orchestrating workflows with Apache Airflow.
- Implementing warehouse transformations with dbt.
- Managing configurations and credentials.
- Troubleshooting distributed execution environments.
- Applying software engineering and DevOps principles to data engineering.

---

## 12. Future Roadmap

| Priority | Deliverable | Status |
|---|---|---|
| 1 | Complete extraction and loading workflows | In progress |
| 2 | Complete dbt transformations | In progress |
| 3 | Validate end-to-end Airflow execution | In progress |
| 4 | Implement incremental loading | Planned |
| 5 | Develop Power BI dashboards | Planned |
| 6 | Implement GitHub Actions CI/CD | Planned |
| 7 | Automate infrastructure with Terraform | Planned |
| 8 | Implement monitoring and alerting | Planned |
| 9 | Optimise performance and cloud costs | Planned |
| 10 | Complete technical documentation | Planned |

---

## 13. Getting Started

### Prerequisites

- Python
- Docker and Docker Compose
- Git
- Google Cloud account
- GCP service account with appropriate permissions
- BigQuery and Google Cloud Storage access
- dbt Core with the BigQuery adapter

### Installation

**1. Clone the repository**

```bash
git clone <repository-url>

cd cdebite-platform
```

**2. Configure environment variables**

Create a `.env` file using `.env.example` as a template.

```env
GCP_PROJECT_ID=
GOOGLE_APPLICATION_CREDENTIALS=
DBT_PROJECT_DIR=
DBT_PROFILES_DIR=
```

Populate the variables with the appropriate configuration.

**3. Configure credentials**

Place the required service account credentials in the configured location. Ensure sensitive files are excluded from version control.

**4. Build the Docker image**

```bash
docker compose build
```

**5. Start the services**

```bash
docker compose up -d
```

**6. Verify Airflow services**

```bash
docker compose ps
```

**7. Access the Airflow interface**

Use the Airflow web interface configured in Docker Compose.

**8. Run the pipeline**

Enable and trigger the food delivery DAG from the Airflow interface.

*Additional setup instructions, connection configuration and troubleshooting guidance will be added as the project develops.*

---

## 14. Conclusion

The Food Delivery Data Engineering Platform is an ongoing project aimed at building a fully automated, cloud-based data pipeline.

The implementation brings together data integration, cloud storage, data warehousing, transformation, orchestration and containerisation into one cohesive architecture.

Beyond delivering an analytical data platform, the project provides an opportunity to apply software engineering principles to practical data engineering problems.

The eventual goal is to establish a production-ready solution that is automated, reliable, scalable, maintainable and capable of supporting business intelligence and operational decision-making.

---

**Author:** [Your Name]  
**Repository:** [GitHub Repository URL]  
**Last Updated:** [Date]
