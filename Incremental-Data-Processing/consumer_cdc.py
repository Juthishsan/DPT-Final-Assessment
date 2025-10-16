from kafka import KafkaConsumer
import json
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Kafka Consumer
consumer = KafkaConsumer(
    'dbserver1.cdc_demo.sales',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    group_id='cdc-consumer'
)

# Dummy ML model (price prediction based on quantity)
model = LinearRegression()
data = pd.DataFrame(columns=['quantity', 'price'])

print("Listening for CDC events...")

for msg in consumer:
    change = json.loads(msg.value.decode('utf-8'))
    payload = change['payload']['after']  # get new data
    if payload:
        # Append new data to dataframe
        new_row = {'quantity': payload['quantity'], 'price': payload['price']}
        data = pd.concat([data, pd.DataFrame([new_row])], ignore_index=True)
        
        # Incrementally train model
        if len(data) > 1:
            X = np.array(data['quantity']).reshape(-1,1)
            y = np.array(data['price'])
            model.fit(X, y)
            print(f"Updated model coefficients: {model.coef_}, intercept: {model.intercept_}")
