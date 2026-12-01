# processing and transforming raw data to curated data

import pandas as pd 
from pathlib import Path 

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / 'data_lake' / 'raw' / 'weather' / 'weather_source.json'
OUTPUT_DIR = BASE_DIR / 'data_lake' / 'processed' / 'weather' 


# reading the raw data file
# Extract
df = pd.read_json(INPUT_FILE)
print('🔎 Raw records:',len(df))

# Transform
# Standardize city names
df["city"] = df["city"].replace({
    "Bangalore": "Bengaluru"
})

# Convert columns to correct types
df["temperature"] = pd.to_numeric(
    df["temperature"],
    errors="coerce"
)

df["humidity"] = pd.to_numeric(
    df["humidity"],
    errors="coerce"
)

df["wind_speed"] = pd.to_numeric(
    df["wind_speed"],
    errors="coerce"
)

# Convert timestamp
df["recorded_at"] = pd.to_datetime(
    df["recorded_at"],
    errors="coerce"
)

# remove missing values
df = df.dropna()

# remove duplicates
df = df.drop_duplicates(subset=["record_id"])


# validate measurements
df = df[(df['temperature'] >= -50) & (df['temperature'] <= 60)]
df = df[(df['humidity'] >= 0) & (df['humidity'] <= 100)]
df = df[df['wind_speed'] >= 0]

# Add partition columns
df["year"] = df["recorded_at"].dt.year
df["month"] = df["recorded_at"].dt.month

print("Processed records:", len(df))

# load
OUTPUT_DIR.mkdir(parents=True,exist_ok=True)

df.to_parquet(
    OUTPUT_DIR,
    engine="pyarrow",
    index=False,
    partition_cols=["year", "month"],
    compression="snappy"
)

print("✅ Processed data saved successfully")
print(f"🔎 Output directory: {OUTPUT_DIR}")