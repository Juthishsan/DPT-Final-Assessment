import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Ensure data folder exists
os.makedirs("../data", exist_ok=True)

# Generate random sales data
num_records = 1000
data = []

start_date = datetime(2023, 1, 1)

for _ in range(num_records):
    record = {
        "order_id": random.randint(1000, 9999),
        "customer_id": random.randint(1, 100),
        "amount": round(random.uniform(10.5, 500.75), 2),
        "order_date": (start_date + timedelta(days=random.randint(0, 365))).strftime("%Y-%m-%d")
    }
    data.append(record)

df = pd.DataFrame(data)
df.to_csv("../data/sales_data.csv", index=False)
print("Random dataset generated at data/sales_data.csv")
