from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    data = {
        "user_id": random.randint(1, 100),
        "event": "ad_click",
        "value": random.randint(1, 10)
    }
    producer.send('events', data)
    print("Sent:", data)
    time.sleep(1)
