import json
import time
from kafka import KafkaProducer

# ---  Callback Function ---
def on_send_success(record_metadata):
    """
    Hàm này được gọi khi tin nhắn được gửi thành công.
    """
    print(f"✅ Gửi thành công: Topic={record_metadata.topic}, Partition={record_metadata.partition}, Offset={record_metadata.offset}")

def on_send_error(excp):
    """
    Hàm này được gọi khi có lỗi xảy ra.
    """
    print(f"❌ Lỗi khi gửi: {excp}")

# --- Configure Producer ---
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092', 'localhost:9192', 'localhost:9292'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8') 
)

# --- Send Testing Data ---
sensor_id = "sensor-temp-001"
print("🚀 Bắt đầu gửi dữ liệu cảm biến...")
for i in range(50):
    message = {
        'sensor_id': sensor_id,
        'temperature': 25 + (i * 0.5),
        'timestamp': round(time.time())
    }

    producer.send('iot-sensors', value=message, key=sensor_id.encode('utf-8')).add_callback(on_send_success).add_errback(on_send_error)
    
    print(f"📤 Đã gửi tin nhắn {i+1}: {message}")
    time.sleep(1) 

producer.flush()
print("✅ Hoàn tất gửi dữ liệu.")