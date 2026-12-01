# Storage Architecture & Cloud Storage

## Overview

This project demonstrates a local data lake architecture built using Python, Pandas, and Parquet.

The project simulates a data engineering pipeline in which raw weather data is generated, cleaned, transformed, partitioned, and converted into curated analytical datasets.

The architecture follows three data layers:

- Raw
- Processed
- Curated

The local implementation mirrors the architecture of cloud-based object storage systems such as AWS S3 and Azure Data Lake Storage Gen2.

## Architecture
![architecrture diagram](arc.svg)

## Project Structure

```text
day3_storage_architecture/
│
├── data_lake/
│   ├── raw/
│   │   └── weather/
│   │       └── weather_source.json
│   │
│   ├── processed/
│   │   └── weather/
│   │       └── year=YYYY/
│   │           └── month=MM/
│   │               └── *.parquet
│   │
│   └── curated/
│       └── analytics/
│           ├── city_weather_summary.csv
│           └── city_weather_summary.parquet
│
├── scripts/
│   ├── generate_raw_data.py
│   ├── process_weather.py
│   └── create_curated_data.py
│
├── docs/
│   └── architecture.md
│
├── .gitignore
└── README.md
```

---

## Tech Stack

- **Python** — Pipeline implementation
- **Pandas** — Data manipulation and transformation
- **PyArrow** — Parquet processing
- **JSON** — Raw data storage
- **Parquet** — Columnar storage format
- **Snappy** — Compression
- **Git & GitHub** — Version control

---

## Data Layers

### 1. Raw Layer

Stores the original generated weather dataset.

**Format:** JSON

**Location:**

```text
data_lake/raw/weather/
```

Characteristics:

- Original source data
- Minimal modification
- Preserves source structure
- Supports reprocessing

---

### 2. Processed Layer

Contains cleaned and validated weather data.

**Format:** Parquet

**Location:**

```text
data_lake/processed/weather/
```

Transformations:

- City name standardization
- Data type conversion
- Missing value handling
- Duplicate removal
- Data validation
- Timestamp processing
- Year and month partitioning

---

### 3. Curated Layer

Contains analytical datasets ready for consumption.

**Formats:** CSV and Parquet

**Location:**

```text
data_lake/curated/analytics/
```

Aggregations:

- Total records per city
- Average temperature
- Minimum temperature
- Maximum temperature
- Average humidity
- Average wind speed

---

## Partitioning

The processed weather dataset is partitioned by:

- Year
- Month

Example:

```text
processed/weather/
├── year=2026/
│   ├── month=1/
│   ├── month=2/
│   └── month=3/
```

Partitioning organizes datasets into logical subsets and allows analytical engines to skip irrelevant partitions when filtering data.

This improves query efficiency when working with larger datasets.

---

## Cloud Architecture Mapping

The local data lake simulates cloud object storage.

| Local Storage | AWS | Azure |
|---|---|---|
| Local data lake | Amazon S3 | ADLS Gen2 |
| Raw data | S3 | ADLS Gen2 |
| Processed data | S3 | ADLS Gen2 |
| Curated data | S3 | ADLS Gen2 |

### Related Cloud Services

| AWS | Azure | Purpose |
|---|---|---|
| Amazon S3 | ADLS Gen2 | Object / data lake storage |
| Amazon RDS | Azure SQL | Relational databases |
| Amazon Redshift | Azure Synapse Analytics | Data warehousing and analytics |
| AWS Glue | Azure Data Factory | Data integration and ETL |
| CloudWatch | Azure Monitor | Monitoring |

---

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd day3_storage_architecture
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install pandas pyarrow
```

---

## Execution

Execute the scripts sequentially.

### Step 1 — Generate Raw Data

```bash
python scripts/generate_raw_data.py
```

Generates 5,000 synthetic weather records and saves them in JSON format.

### Step 2 — Process Raw Data

```bash
python scripts/process_weather.py
```

Reads raw JSON, performs cleaning and validation, converts the data to Parquet, and partitions it by year and month.

### Step 3 — Generate Curated Analytics

```bash
python scripts/create_curated_data.py
```

Reads processed data and creates city-level weather analytics in CSV and Parquet formats.

---

## Output

### Raw

```text
weather_source.json
```

### Processed

```text
Partitioned Parquet datasets
```

### Curated

```text
city_weather_summary.csv
city_weather_summary.parquet
```

---

## Concepts Demonstrated

- OLTP vs OLAP
- Data lake vs data warehouse vs data mart
- Object storage vs database storage
- Raw, processed, and curated data layers
- ETL pipeline
- Data validation
- JSON and Parquet
- Columnar storage
- Data partitioning
- Partition pruning
- Star schema fundamentals
- AWS S3
- Azure ADLS Gen2
- RDS vs Redshift
- Azure SQL vs Synapse Analytics

---

## Architecture Documentation

Detailed architecture and data flow:

[Architecture Documentation](/storage_architecture/docs/architecture.md)

---

## Learning Objective

Understand how data is stored, transformed, organized, and prepared for analytical workloads in a modern data lake architecture, while connecting local implementation concepts to cloud data engineering services.