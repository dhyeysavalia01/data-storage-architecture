import random
import json
from datetime import datetime,timedelta
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / 'data_lake' / 'raw' / 'weather'
OUTPUT_FILE = OUTPUT_DIR / "weather_source.json"


# available cities
cities = [
    "Bangalore","Mumbai",
    "Delhi","Chennai",
    "Hyderabad","Pune",
    "Ahmedabad","Kolkata"
]

records = [] # will hold all 
start_date = datetime(2026,1,1) # Accepting date in conventional format

for i in range(5000):
    city = random.choice(cities)

    recorded_at = start_date + timedelta(hours=random.randint(0, 8760))
    
    record = {      # premaring a synthetic record
        "record_id": i + 1,
        "city": city,
        "temperature": round(random.uniform(15, 42), 2),
        "humidity": random.randint(20, 95),
        "wind_speed": round(random.uniform(0, 40), 2),
        "recorded_at": recorded_at.isoformat()
    }

    records.append(record)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_FILE,'w') as f:
    json.dump(records, f, indent=4)

print(f'✅ {len(records)} records generated and saved to {OUTPUT_FILE}')
