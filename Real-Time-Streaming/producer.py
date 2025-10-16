from kafka import KafkaProducer
import json, time, random

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

while True:
    data = {
        'temperature': round(random.uniform(20, 35), 2),
        'humidity': round(random.uniform(40, 80), 2),
        'pressure': round(random.uniform(950, 1050), 2)
    }
    producer.send('sensor-data', value=data)
    print(f"Produced: {data}")
    time.sleep(1)
