# Data Lake Architecture

## Overview

This project implements a local data lake architecture
that mimics cloud-based object storage systems.

## Architecture
![arc](/storage_architecture/arc.svg)

## Data Flow

### 1. Data Source

Synthetic weather records are generated to simulate data received from an external API or source system.

The dataset contains:

- Record ID
- City
- Temperature
- Humidity
- Wind speed
- Recorded timestamp

The generator produces 5,000 records.

---

### 2. Raw Layer

**Location:**

```text
data_lake/raw/weather/
```

**Format:** JSON

The raw layer stores incoming data in its original format without performing analytical transformations.

Purpose:

- Preserve source data
- Maintain data lineage
- Support reprocessing
- Provide a reference for validating transformations

---

### 3. Processed Layer

**Location:**

```text
data_lake/processed/weather/
```

**Format:** Parquet

Processing operations include:

- Data type conversion
- City name standardization
- Missing value handling
- Duplicate removal
- Data validation
- Timestamp processing
- Partitioning

The processed dataset is stored in Parquet format using Snappy compression.

---

### 4. Partitioning

Processed data is partitioned using:

- Year
- Month

Example:

```text
data_lake/processed/weather/
├── year=2026/
│   ├── month=1/
│   ├── month=2/
│   ├── month=3/
│   └── ...
```

Partitioning allows analytical engines to skip irrelevant data when queries filter on partition columns.

This concept is known as partition pruning.

---

### 5. Curated Layer

**Location:**

```text
data_lake/curated/analytics/
```

The curated layer contains analytical datasets derived from the processed data.

Aggregations are performed at the city level.

Metrics include:

- Total records
- Average temperature
- Minimum temperature
- Maximum temperature
- Average humidity
- Average wind speed

Output formats:

- CSV
- Parquet

These datasets can be consumed by BI dashboards, analysts, or downstream applications.

---

## Storage Architecture

The project uses a folder-based storage architecture to simulate cloud object storage.

| Layer | Purpose | Format |
|---|---|---|
| Raw | Preserve original source data | JSON |
| Processed | Cleaned and validated data | Parquet |
| Curated | Analytical datasets | CSV / Parquet |

---

## Cloud Mapping

The local architecture can be mapped conceptually to cloud storage.

| Local Architecture | AWS | Azure |
|---|---|---|
| Local data lake | Amazon S3 | ADLS Gen2 |
| Raw layer | S3 objects | ADLS files |
| Processed layer | S3 objects | ADLS files |
| Curated layer | S3 objects | ADLS files |

The local folder structure represents storage prefixes and directory organization within cloud storage.

---

## Technologies Used

- Python
- Pandas
- PyArrow
- JSON
- Parquet
- Snappy Compression
- Git

---

## Pipeline Summary

```text
Weather Data Generation
        |
        v
Raw JSON Storage
        |
        v
Data Extraction
        |
        v
Validation and Cleaning
        |
        v
Transformation
        |
        v
Partitioned Parquet Storage
        |
        v
City-Level Aggregation
        |
        v
Curated CSV / Parquet
        |
        v
Analytics and Consumption
```

---

## Learning Outcomes

- Understanding OLTP and OLAP
- Understanding data lakes, data warehouses, and data marts
- Understanding object storage
- Implementing raw, processed, and curated data layers
- Working with JSON and Parquet
- Implementing data cleaning and validation
- Understanding partitioning and partition pruning
- Understanding star schema fundamentals
- Mapping local storage architecture to AWS and Azure