## Bước 1: Khởi động cụm Docker (HDFS + Spark)

```powershell
cd spark-hdfs-lab
docker compose up -d
```

Kiểm tra đủ 7 container đang chạy:

```powershell
docker compose ps
```

Kiểm tra qua trình duyệt:

| UI | Địa chỉ |
|---|---|
| HDFS NameNode | http://localhost:9870 |
| Spark Master | http://localhost:8080 |

---

## Bước 2: Đưa csv lên HDFS

### 2.2 Copy file vào container `namenode`

```powershell
docker cp sample.csv namenode:/sample.csv
```

### 2.3 Vào container và đưa file lên HDFS

```powershell
docker exec -it namenode bash
```

Bên trong container:

```bash
hdfs dfs -mkdir -p /data
hdfs dfs -put /sample.csv /data/sample.csv
hdfs dfs -ls /data
hdfs dfs -cat /data/sample.csv
exit
```


## Bước 3: Submit job lên cluster

### 3.1 Copy file `.py` vào container `spark-master`

```powershell
docker cp main.py spark-master:/main.py
```

### 3.2 Vào container và chạy `spark-submit`

```powershell
docker exec -it spark-master bash
```

Chạy lệnh submit

```bash
/spark/bin/spark-submit --master spark://spark-master:7077 /read_write_csv.py
```

### 3.3 Theo dõi trên Spark UI

- `http://localhost:8080` → xem ứng dụng đang chạy, được phân cho worker nào
- Output trực tiếp trên console: chính là **log của Driver**

---

## Bước 5: Kiểm tra kết quả

### Kết quả ghi trên HDFS

```bash
docker exec -it namenode bash
hdfs dfs -ls /data/output_hdfs
hdfs dfs -cat /data/output_hdfs/*.csv
exit
```

### Kết quả ghi local (kiểm tra cả 2 worker vì không chắc task chạy ở đâu)

```powershell
docker exec -it spark-worker-1 cat /tmp/output_local/*.csv
docker exec -it spark-worker-2 cat /tmp/output_local/*.csv
```

---

## Dừng docker

```powershell
docker compose down        # giữ lại dữ liệu (volume)
docker compose down -v     # xoá luôn dữ liệu HDFS đã lưu
```
