# Kafka Cluster on Docker (KRaft Mode)

Dự án này cung cấp một thiết lập Docker Compose hoàn chỉnh để tạo ra một cluster Apache Kafka gồm 3 node trên máy local. Cluster được chạy ở chế độ **KRaft**, loại bỏ hoàn toàn sự phụ thuộc vào ZooKeeper, giúp kiến trúc đơn giản và hiện đại hơn.

Thiết lập này mô phỏng một môi trường "real-world" thu nhỏ, bao gồm giao diện web để quản lý và các ví dụ Producer/Consumer bằng Python để minh họa một luồng dữ liệu thời gian thực có khả năng chịu lỗi.

## ✨ Các tính năng chính

* **Cluster Kafka 3-Node**: Gồm 3 broker, cho phép sao lưu dữ liệu và chịu lỗi.
* **Chế độ KRaft**: Kiến trúc Kafka hiện đại, không cần ZooKeeper.
* **Khả năng chịu lỗi (Fault-Tolerant)**: Dữ liệu được sao chép với `replication-factor=3`.
* **Giao diện Web (Kafka UI)**: Giao diện trực quan để quản lý cluster, duyệt topic và xem message.
* **Lưu trữ bền bỉ (Persistent Storage)**: Dữ liệu của Kafka sẽ không bị mất sau khi khởi động lại cluster.
* **Ví dụ Producer & Consumer bằng Python**: Minh họa cách một ứng dụng thực tế tương tác với Kafka.
* **Quản lý môi trường bằng `uv`**: Sử dụng `uv` để tạo môi trường ảo và quản lý thư viện Python.

---

## 📋 Yêu cầu

Trước khi bắt đầu, hãy đảm bảo bạn đã cài đặt các công cụ sau:

1.  **Docker & Docker Compose**: [Hướng dẫn cài đặt Docker](https://docs.docker.com/get-docker/)
2.  **Python 3.8+**
3.  **uv**: Công cụ quản lý môi trường Python. Nếu chưa có, hãy cài đặt bằng lệnh:
    ```bash
    pip install uv
    ```

---

## 🚀 Hướng dẫn Cài đặt và Chạy

Thực hiện các bước sau trong terminal của bạn.

### Bước 1: Clone Repository

Đầu tiên, clone repository này về máy của bạn:

```bash
git clone <URL_REPOSITORY_CỦA_BẠN>
cd <TÊN_THƯ_MỤC_DỰ_ÁN>
```

### Bước 2: Thiết lập Môi trường Python

Chúng ta sẽ tạo một môi trường ảo riêng cho dự án để cài đặt các thư viện cần thiết.

```bash
# 1. Tạo môi trường ảo trong thư mục .venv
uv venv

# 2. Cài đặt thư viện kafka-python
uv pip install kafka-python
```

### Bước 3: Chuẩn bị Thư mục Dữ liệu

Cluster Kafka cần các thư mục trên máy của bạn để lưu trữ dữ liệu một cách bền bỉ.

```bash
mkdir -p kafka1/data kafka2/data kafka3/data
```
**Lưu ý quan trọng (Nếu dùng Linux/WSL):** Docker có thể gặp vấn đề về quyền truy cập. Nếu cluster không khởi động được với lỗi `Permission denied`, hãy chạy lệnh sau để cấp quyền ghi cho các thư mục:
```bash
sudo chmod -R 777 kafka1/data kafka2/data kafka3/data
```

### Bước 4: Khởi động Kafka Cluster

Bây giờ, hãy dựng toàn bộ hạ tầng (3 broker Kafka + Kafka UI) bằng một lệnh duy nhất.

```bash
docker-compose up -d
```
Đợi khoảng 1-2 phút để các broker có thời gian khởi động hoàn toàn và bầu cử controller. Bạn có thể kiểm tra trạng thái bằng lệnh:
```bash
docker-compose ps
```
Khi thấy cả 4 container (`kafka1`, `kafka2`, `kafka3`, `kafka-ui`) đều có trạng thái `running`, cluster của bạn đã sẵn sàng.

### Bước 5: Tạo Topic

Chúng ta sẽ tạo một topic tên là `iot-sensors` để mô phỏng dữ liệu từ cảm biến.

```bash
docker-compose exec kafka1 kafka-topics \
--bootstrap-server kafka1:29092 \
--create \
--topic iot-sensors \
--partitions 3 \
--replication-factor 3
```
Lệnh này sẽ tạo topic với 3 partition và 3 bản sao, đảm bảo dữ liệu được phân tán và an toàn.

---

## 🧪 Chạy Thử nghiệm (Test)

Để kiểm tra xem hệ thống có hoạt động đúng không, hãy mở **hai cửa sổ terminal riêng biệt** trong thư mục dự án.

#### 1. Chạy Consumer (Terminal 1)

Trong terminal đầu tiên, chạy script consumer. Nó sẽ bắt đầu lắng nghe tin nhắn từ topic `iot-sensors`.

```bash
python consumer.py
```
Bạn sẽ thấy thông báo: `📡 Consumer đang lắng nghe topic 'iot-sensors'...`

#### 2. Chạy Producer (Terminal 2)

Trong terminal thứ hai, chạy script producer. Nó sẽ gửi 10 tin nhắn mô phỏng dữ liệu nhiệt độ.

```bash
python producer.py
```
**Quan sát:** Ngay khi producer gửi tin nhắn, bạn sẽ thấy chúng xuất hiện gần như ngay lập tức ở cửa sổ terminal của consumer.

---

## 🖥️ Khám phá bằng Giao diện Web (Kafka UI)

Đây là cách dễ nhất để xem "bên trong" cluster của bạn.

1.  Mở trình duyệt web.
2.  Truy cập vào địa chỉ: **`http://localhost:8080`**
3.  Bạn có thể duyệt qua các **Brokers**, xem **Topics**, và thậm chí nhấn vào topic `iot-sensors` để xem chi tiết các **Messages** bạn vừa gửi.

---

## 🛡️ Thử nghiệm Khả năng chịu lỗi (Fault Tolerance)

Đây là bài kiểm tra để chứng minh sức mạnh của cluster.

1.  Để cho `consumer.py` vẫn đang chạy.
2.  Chạy lại `producer.py` để gửi một luồng dữ liệu mới.
3.  Trong khi producer đang gửi, mở một terminal thứ ba và **tắt một broker**:
    ```bash
    docker-compose stop kafka2
    ```
4.  **Quan sát:** Bạn sẽ thấy producer và consumer có thể bị "khựng" lại trong vài giây. Đây là lúc cluster đang tự động bầu một leader mới cho các partition bị ảnh hưởng. Sau đó, luồng dữ liệu sẽ **tự động phục hồi và tiếp tục chảy** mà không bị mất tin nhắn.

---

## 🧹 Dọn dẹp

Sau khi đã thử nghiệm xong, hãy tắt và xóa toàn bộ cluster bằng lệnh sau:

```bash
# Dừng và xóa các container, network
docker-compose down

# Nếu bạn muốn xóa cả dữ liệu đã lưu (trong các thư mục data), hãy thêm cờ -v
docker-compose down -v
```