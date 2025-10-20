import json
from kafka import KafkaConsumer

# ---Configure Consumer ---
# Connect broker và group_id 
consumer = KafkaConsumer(
    'iot-sensors', # Topic name
    bootstrap_servers=['localhost:9092', 'localhost:9192', 'localhost:9292'],
    group_id='iot-dashboard-group', # Name of consumer group
    auto_offset_reset='earliest', # Read form beginning if no offset is committed
    value_deserializer=lambda m: json.loads(m.decode('utf-8')) 
)

print("📡 Consumer đang lắng nghe topic 'iot-sensors'...")


try:
    for message in consumer:
        print(f"📥 Nhận được: Partition={message.partition}, Offset={message.offset}, Key={message.key.decode('utf-8')}, Value={message.value}")
except KeyboardInterrupt:
    print("🛑 Đã dừng consumer.")
finally:
    consumer.close()