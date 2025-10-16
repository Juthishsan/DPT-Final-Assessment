from kafka import KafkaConsumer
import json, numpy as np, joblib, pandas as pd
from collections import deque

model = joblib.load('model.pkl')
consumer = KafkaConsumer(
    'sensor-data',
    bootstrap_servers=['localhost:9092'],
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

window = deque(maxlen=5)  # rolling window

for message in consumer:
    data = message.value
    window.append(data)
    df = pd.DataFrame(list(window))
    
    avg_temp = df['temperature'].mean()
    avg_hum = df['humidity'].mean()

    X_pred = np.array([[avg_temp, avg_hum]])
    y_pred = model.predict(X_pred)[0]

    print(f"Received: {data}")
    print(f"Rolling Avg → Temp: {avg_temp:.2f}, Humidity: {avg_hum:.2f}")
    print(f"Predicted Value: {y_pred:.2f}\n")
