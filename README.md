<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Amiel Esplana. Threat detection and data engineering. I build detection systems and the data platforms underneath them. Currently Threat Detection and Analysis Engineer at Bumble Inc.">
</picture>

I'm a data and threat detection engineer with a background in fraud and anti-money laundering. I design the data models, pipelines and detection logic that find what doesn't belong, and I've worked on both sides of it: as an analyst investigating cases, and as an engineer building the systems analysts rely on.

## Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contributions-dark.svg">
  <img src="assets/contributions-light.svg" width="100%" alt="Contribution heatmap for the last year, combining @alesplana and @AmielBumble">
</picture>
<!-- heatmap-note:start -->
<sub>Combined contributions from <a href="https://github.com/alesplana">@alesplana</a> and <a href="https://github.com/AmielBumble">@AmielBumble</a>. Last updated 11 Dec 2026, 22:05 UTC.</sub>
<!-- heatmap-note:end -->

## Skills

### Data engineering and pipelines

<img src="https://img.shields.io/badge/Python-234378?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/SQL-234378?style=flat-square" alt="SQL"> <img src="https://img.shields.io/badge/ETL-234378?style=flat-square" alt="ETL"> <img src="https://img.shields.io/badge/Apache_Airflow-234378?style=flat-square&logo=apacheairflow&logoColor=white" alt="Apache Airflow"> <img src="https://img.shields.io/badge/MWAA-234378?style=flat-square" alt="MWAA"> <img src="https://img.shields.io/badge/AWS_Step_Functions-234378?style=flat-square" alt="AWS Step Functions"> <img src="https://img.shields.io/badge/CI%2FCD-234378?style=flat-square&logo=githubactions&logoColor=white" alt="CI/CD">

- Replaced MWAA with AWS Step Functions for a bank's data hub, cutting orchestration costs by **90%**, and moved deployments to CI/CD.
- Automated loading of AML reports into the data hub, cutting manual work by **60%**.

### Cloud and streaming architecture

<img src="https://img.shields.io/badge/Google_Cloud-234378?style=flat-square&logo=googlecloud&logoColor=white" alt="Google Cloud"> <img src="https://img.shields.io/badge/Spanner-234378?style=flat-square&logo=googlecloud&logoColor=white" alt="Spanner"> <img src="https://img.shields.io/badge/Pub%2FSub-234378?style=flat-square&logo=googlecloud&logoColor=white" alt="Pub/Sub"> <img src="https://img.shields.io/badge/Kafka-234378?style=flat-square&logo=apachekafka&logoColor=white" alt="Kafka"> <img src="https://img.shields.io/badge/AWS-234378?style=flat-square" alt="AWS"> <img src="https://img.shields.io/badge/Amazon_Redshift-234378?style=flat-square&logo=amazonredshift&logoColor=white" alt="Amazon Redshift"> <img src="https://img.shields.io/badge/Amazon_QuickSight-234378?style=flat-square" alt="Amazon QuickSight">

- Own the design of event-driven ingestion pipelines on a Trust & Safety platform built on Spanner, Pub/Sub and Kafka.
- Migrating detection rules and data collection from a monolithic rule engine to cloud-native microservices on GCP.

### Data modelling and graph databases

<img src="https://img.shields.io/badge/Data_modelling-234378?style=flat-square" alt="Data modelling"> <img src="https://img.shields.io/badge/Spanner_Graph-234378?style=flat-square&logo=googlecloud&logoColor=white" alt="Spanner Graph"> <img src="https://img.shields.io/badge/Property_graphs-234378?style=flat-square" alt="Property graphs"> <img src="https://img.shields.io/badge/Schema_design-234378?style=flat-square" alt="Schema design"> <img src="https://img.shields.io/badge/PostgreSQL-234378?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">

- Designed the Spanner Graph schema for a threat detection engine, now in production. An interleaved variant ran multi-hop fraud queries **4.5× faster** (4.23 ms against 19.24 ms).
- Led the data architecture for real-time threat detection: user sessions, device fingerprinting and violation tracking.

### Threat detection, fraud and AML

<img src="https://img.shields.io/badge/Threat_detection-234378?style=flat-square" alt="Threat detection"> <img src="https://img.shields.io/badge/Fraud-234378?style=flat-square" alt="Fraud"> <img src="https://img.shields.io/badge/AML-234378?style=flat-square" alt="AML"> <img src="https://img.shields.io/badge/Transaction_monitoring-234378?style=flat-square" alt="Transaction monitoring"> <img src="https://img.shields.io/badge/KYC-234378?style=flat-square" alt="KYC"> <img src="https://img.shields.io/badge/NICE_Actimize-234378?style=flat-square" alt="NICE Actimize">

- Consolidated alert monitoring: **64% fewer alerts** (1,300 to 472 a month) and signal-to-noise up from 6% to 15%.
- Retuned fraud rules at a payments company: false positives down from **59% to 24%**, true match rate up from 41% to 76%.
- A digital bank's first transaction monitoring analyst; integrated the core banking system with NICE Actimize before launch.

### Machine learning

<img src="https://img.shields.io/badge/scikit--learn-234378?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn"> <img src="https://img.shields.io/badge/PyTorch-234378?style=flat-square&logo=pytorch&logoColor=white" alt="PyTorch"> <img src="https://img.shields.io/badge/pandas-234378?style=flat-square&logo=pandas&logoColor=white" alt="pandas"> <img src="https://img.shields.io/badge/Polars-234378?style=flat-square&logo=polars&logoColor=white" alt="Polars"> <img src="https://img.shields.io/badge/NetworkX-234378?style=flat-square" alt="NetworkX"> <img src="https://img.shields.io/badge/CRF-234378?style=flat-square" alt="CRF"> <img src="https://img.shields.io/badge/Feature_engineering-234378?style=flat-square" alt="Feature engineering">

- MSc dissertation: compared five model families for suspicious transaction classification on synthetic J.P. Morgan AML and fraud data, with entity-level splits to prevent leakage and behavioural, temporal and network features.
- Helped design the feature store and ML feature stream for real-time threat detection.

### Backend and tooling

<img src="https://img.shields.io/badge/FastAPI-234378?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI"> <img src="https://img.shields.io/badge/SQLAlchemy-234378?style=flat-square&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy"> <img src="https://img.shields.io/badge/PostgreSQL-234378?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL"> <img src="https://img.shields.io/badge/JavaScript-234378?style=flat-square&logo=javascript&logoColor=white" alt="JavaScript"> <img src="https://img.shields.io/badge/Slack_workflows-234378?style=flat-square" alt="Slack workflows"> <img src="https://img.shields.io/badge/Jira-234378?style=flat-square&logo=jira&logoColor=white" alt="Jira">

- Built an internal schema management tool for Spanner: SQLAlchemy code generation, Avro import, property graph DDL and LLM-assisted schema review.
- Automated alert outcome logging with a Slack workflow, replacing manual entry into spreadsheets.

## Projects

| Project | What it is | Result |
| --- | --- | --- |
| [**CRFNameClassifier_Fil**](https://github.com/alesplana/CRFNameClassifier_Fil) | Conditional random field model that parses Filipino full names, trained on 1.18 million scraped names. | `98% accuracy` `0.97 macro-F1` |
| [**rm-mapping**](https://github.com/alesplana/rm-mapping) | My BSc thesis: clusters Raman hyperspectral images with PCA and k-means into false-colour maps. | `open source` |

## Credentials

| Certification or membership | Issuer | Year |
| --- | --- | --- |
| Professional Data Engineer | Google Cloud | `2026` |
| Azure AI Fundamentals | Microsoft | `2024` |
| Professional Member (MBCS) | BCS, The Chartered Institute for IT | `current` |

| Education | Institution | Year |
| --- | --- | --- |
| MSc Data Science | University of the West of England, Bristol | `2025` |
| BSc Applied Physics (Health Physics) | University of the Philippines Manila | `2021` |
