# data ready for ananlysis
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "data_lake" / "processed" / "weather"
OUTPUT_DIR = BASE_DIR  / "data_lake" / "curated" / "analytics"

# read procesed data
df = pd.read_parquet(INPUT_DIR)
print(f'🚀 {len(df)} records loaded')

# analytics transformation
city_summary = df.groupby('city').agg(
    total_records=("record_id", "count"),
    avg_temperature=("temperature", "mean"),
    min_temperature=("temperature", "min"),
    max_temperature=("temperature", "max"),
    avg_humidity=("humidity", "mean"),
    avg_wind_speed=("wind_speed", "mean")
).reset_index()

# Round decimal values
numeric_columns = city_summary.select_dtypes(include="number").columns
city_summary[numeric_columns] = city_summary[numeric_columns].round(2)

# Descending Sort by average temperature
city_summary = city_summary.sort_values("avg_temperature",ascending=False)


# save data
OUTPUT_DIR.mkdir(parents=True,exist_ok=True)

csv_output = OUTPUT_DIR / "city_weather_summary.csv"
parquet_output = OUTPUT_DIR / "city_weather_summary.parquet"

city_summary.to_csv(csv_output,index=False)

city_summary.to_parquet(parquet_output,index=False)

print("\nCurated dataset:")
print(city_summary)

print("\nCurated files created:")
print(csv_output)
print(parquet_output)