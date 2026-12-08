<img width="920" height="595" alt="image" src="https://github.com/user-attachments/assets/47f5789d-785f-474b-8835-ec87c128256c" /><img width="920" height="595" alt="image" src="https://github.com/user-attachments/assets/b11df3a9-0aa5-4ac0-a9fa-b5b63f3b9eab" /><img width="920" height="595" alt="image" src="https://github.com/user-attachments/assets/eea7080e-b011-47c2-8334-b95c2f252e2b" />
# XÂY DỰNG PHẦN MỀM PHÁT HIỆN GIAN LẬN TRONG GIAO DỊCH TÀI CHÍNH BẰNG MACHINE LEARNING VÀ DEEP LEARNING

# PHẦN I. HƯỚNG DẪN CÀI ĐẶT

## 1. Giới thiệu hệ thống

Hệ thống được xây dựng nhằm hỗ trợ phát hiện các giao dịch tài chính có dấu hiệu gian lận thông qua việc ứng dụng Machine Learning và Deep Learning trên tập dữ liệu BankSim.

Đề tài thực hiện xây dựng, huấn luyện và đánh giá năm mô hình:

- Isolation Forest.
- Random Forest.
- XGBoost.
- Artificial Neural Network (ANN).
- Autoencoder.

Dựa trên kết quả thực nghiệm, mô hình XGBoost được lựa chọn để tích hợp vào phần mềm. Hệ thống đồng thời sử dụng phương pháp TreeSHAP nhằm giải thích mức độ đóng góp của các đặc trưng vào kết quả dự đoán.

Phần mềm được xây dựng theo kiến trúc Frontend – Backend, sử dụng Streamlit, FastAPI và PostgreSQL, hỗ trợ người dùng thực hiện dự đoán, theo dõi lịch sử và thống kê kết quả phân tích giao dịch.

### 1.1. Đường dẫn hệ thống

- Website: [BankSim Fraud Detection](https://banksim-fraud-detection.streamlit.app/)
- Backend API: [FastAPI](https://banksim-fraud-backend.onrender.com/)
- API Documentation: [Swagger UI](https://banksim-fraud-backend.onrender.com/docs)
- GitHub: [DATN_fraud](https://github.com/thanhhien0402/DATN_fraud)

### 1.2. Chức năng chính

- Đăng ký và đăng nhập tài khoản.
- Phân tích và dự đoán giao dịch tài chính.
- Phân loại giao dịch bình thường hoặc có dấu hiệu gian lận.
- Giải thích kết quả dự đoán bằng TreeSHAP.
- Thống kê và trực quan hóa kết quả giao dịch.
- Lưu trữ lịch sử giao dịch.
- Tìm kiếm và lọc lịch sử giao dịch.

### 1.3. Kiến trúc hệ thống

Người dùng: Tương tác với hệ thống thông qua giao diện Web để gửi yêu cầu kiểm tra giao dịch và xem kết quả phát hiện gian lận.
Giao diện Web: Tiếp nhận thao tác của người dùng, gửi yêu cầu đến Backend API và hiển thị kết quả xử lý được trả về.
Backend API: Đóng vai trò trung gian, tiếp nhận và xử lý yêu cầu từ giao diện Web, thực hiện truy vấn hoặc lưu trữ dữ liệu trong PostgreSQL, đồng thời gửi dữ liệu đến AI Service để nhận kết quả dự đoán.
PostgreSQL Database: Là cơ sở dữ liệu dùng để lưu trữ và quản lý thông tin của hệ thống, hỗ trợ Backend API truy xuất và cập nhật dữ liệu khi cần thiết.
AI Service: Tiếp nhận dữ liệu từ Backend API, sử dụng mô hình đã huấn luyện để phân tích và dự đoán khả năng gian lận của giao dịch, sau đó trả kết quả về Backend API.

### 1.4. Kết quả thực nghiệm

Tập dữ liệu BankSim gồm 594.643 giao dịch, trong đó có 7.200 giao dịch gian lận. Dữ liệu được phân chia theo thứ tự thời gian thành tập huấn luyện, tập xác thực và tập kiểm thử.

| Tập dữ liệu | Khoảng Step | Tổng giao dịch | Giao dịch gian lận |
|---|---|---:|---:|
| Train | 0–125 | 396.332 | 5.040 |
| Validation | 126–152 | 98.194 | 1.080 |
| Test | 153–179 | 100.117 | 1.080 |
| Tổng cộng | 0–179 | 594.643 | 7.200 |

Kết quả đánh giá các mô hình trên tập kiểm thử:

| Mô hình | Precision | Recall | F1-score | PR-AUC |
|---|---:|---:|---:|---:|
| Isolation Forest | 3,15% | 29,26% | 5,68% | 3,68% |
| Random Forest | 87,27% | 78,06% | 82,40% | 89,83% |
| **XGBoost** | **89,32%** | 78,24% | **83,42%** | **92,13%** |
| ANN | 78,71% | **84,91%** | 81,69% | 91,18% |
| Autoencoder | 34,11% | 53,98% | 41,81% | 32,06% |

Mô hình XGBoost được lựa chọn để triển khai do đạt kết quả tốt nhất về Precision, F1-score và PR-AUC trong các mô hình khảo sát.

## 2. Yêu cầu môi trường

| Thành phần | Yêu cầu |
|---|---|
| Hệ điều hành | Windows 10/11, macOS hoặc Linux |
| Ngôn ngữ lập trình | Python 3.12.9 |
| Công cụ lập trình | Visual Studio Code hoặc IDE tương đương |
| Quản lý mã nguồn | Git |
| Cơ sở dữ liệu | PostgreSQL |
| Công cụ quản trị cơ sở dữ liệu | pgAdmin 4 hoặc Supabase Dashboard |
| Frontend | Streamlit |
| Backend | FastAPI |
| Trình duyệt | Google Chrome, Microsoft Edge hoặc Safari |
| Kết nối Internet | Cần thiết khi tải thư viện hoặc sử dụng cơ sở dữ liệu trực tuyến |

## 3. Cấu trúc thư mục triển khai

Các thành phần chính của dự án:

```text
DATN_fraud/
├── app/
│   ├── backend/
│   │   ├── routes/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── security.py
│   │   ├── model_loader.py
│   │   ├── preprocessing.py
│   │   ├── prediction_service.py
│   │   └── explanation_service.py
│   └── frontend/
│       ├── api/
│       ├── views/
│       │   └── predict.py
│       └── main.py
├── data/
├── models/
│   ├── xgboost.pkl
│   ├── encoder.pkl
│   ├── xgboost_features.pkl
│   └── xgboost_threshold.txt
├── notebooks/
├── results/
├── requirements-backend.txt
├── requirements-frontend.txt
├── render.yaml
├── .gitignore
└── README.md
```

## 4. Các bước cài đặt hệ thống

### Bước 1: Tải mã nguồn

Tải mã nguồn từ thư mục bàn giao đồ án hoặc repository GitHub:

https://github.com/thanhhien0402/DATN_fraud

Trong trường hợp sử dụng Git, thực hiện lệnh:

```bash
git clone https://github.com/thanhhien0402/DATN_fraud.git
cd DATN_fraud
```

Sau đó, mở thư mục dự án bằng Visual Studio Code.

### Bước 2: Tạo môi trường ảo Python

Kiểm tra phiên bản Python:

```powershell
py -3.12 --version
```

Tạo môi trường ảo trên Windows:

```powershell
py -3.12 -m venv .venv
```

Kích hoạt môi trường ảo:

```powershell
.\.venv\Scripts\Activate.ps1
```

Đối với macOS hoặc Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Sau khi kích hoạt thành công, Terminal sẽ hiển thị tiền tố `(.venv)`.

### Bước 3: Cài đặt các thư viện

Cập nhật công cụ quản lý thư viện:

```bash
python -m pip install --upgrade pip
```

Cài đặt thư viện Backend và Frontend:

```bash
python -m pip install -r requirements-backend.txt -r requirements-frontend.txt
```

Các thư viện chính được sử dụng trong hệ thống:

| Thư viện | Phiên bản | Chức năng |
|---|---|---|
| Streamlit | 1.67.0 | Xây dựng giao diện |
| FastAPI | 0.162.3 | Xây dựng Backend API |
| Uvicorn | 0.54.0 | Khởi chạy Backend |
| Pandas | 3.1.1 | Xử lý dữ liệu |
| NumPy | 2.5.4 | Hỗ trợ tính toán |
| Scikit-learn | 1.9.1 | Tiền xử lý và học máy |
| XGBoost | 3.4.1 | Dự đoán và giải thích mô hình |
| Joblib | 1.6.0 | Đọc mô hình đã huấn luyện |
| Plotly | 7.1.0 | Trực quan hóa dữ liệu |
| SQLAlchemy | 2.1.8 | Quản lý và truy xuất cơ sở dữ liệu |
| Psycopg | 3.3.8 | Kết nối PostgreSQL |
| PyJWT | 2.15.1 | Xác thực bằng JWT |
| Python-dotenv | 1.2.4 | Đọc biến môi trường |

### Bước 4: Cài đặt và cấu hình cơ sở dữ liệu

Hệ thống sử dụng PostgreSQL để lưu trữ thông tin tài khoản, giao dịch và kết quả dự đoán.

Có thể sử dụng PostgreSQL trên máy tính cá nhân hoặc PostgreSQL trực tuyến thông qua Supabase.

#### Cách 1: Sử dụng PostgreSQL trên máy tính cá nhân

1. Tải và cài đặt PostgreSQL tại https://www.postgresql.org/download/.
2. Cài đặt công cụ quản trị pgAdmin 4.
3. Khởi động PostgreSQL.
4. Mở pgAdmin 4 và kết nối với máy chủ PostgreSQL.
5. Tạo cơ sở dữ liệu mới có tên `banksim_fraud`.
6. Ghi nhận thông tin máy chủ, cổng kết nối, tên cơ sở dữ liệu, tài khoản và mật khẩu.

#### Cách 2: Sử dụng PostgreSQL trực tuyến trên Supabase

1. Truy cập https://supabase.com/.
2. Đăng ký hoặc đăng nhập tài khoản.
3. Tạo Project mới.
4. Chờ quá trình khởi tạo cơ sở dữ liệu hoàn tất.
5. Mở mục Connect để lấy thông tin kết nối PostgreSQL.
6. Lựa chọn phương thức kết nối phù hợp với môi trường mạng, chẳng hạn Session Pooler.
7. Ghi nhận thông tin Host, Port, Database, User và Password.

### Bước 5: Thiết lập biến môi trường

Tại thư mục gốc của dự án, tạo tập tin `.env`.

Đối với PostgreSQL trên máy tính cá nhân:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=banksim_fraud
DB_USER=postgres
DB_PASSWORD=YOUR_DATABASE_PASSWORD

JWT_SECRET_KEY=YOUR_SECRET_KEY
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Đối với PostgreSQL trên Supabase:

```env
DB_HOST=YOUR_SUPABASE_HOST
DB_PORT=5432
DB_NAME=postgres
DB_USER=YOUR_SUPABASE_USER
DB_PASSWORD=YOUR_DATABASE_PASSWORD

JWT_SECRET_KEY=YOUR_SECRET_KEY
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Thay thế các giá trị mẫu bằng thông tin kết nối thực tế. Cổng kết nối cần phù hợp với thông tin được Supabase cung cấp.

Có thể tạo khóa bí mật JWT bằng lệnh:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Sao chép kết quả vào biến `JWT_SECRET_KEY`.

**Lưu ý:** Không công khai tập tin `.env`, mật khẩu cơ sở dữ liệu hoặc khóa bí mật JWT trên GitHub.

### Bước 6: Khởi tạo cơ sở dữ liệu

Sau khi cấu hình tập tin `.env`, kiểm tra kết nối PostgreSQL bằng lệnh:

```bash
python -c "from app.backend.database import test_connection; test_connection()"
```

Nếu kết nối thành công, thực hiện khởi tạo các bảng thông qua SQLAlchemy:

```bash
python -c "from app.backend.database import Base, engine; import app.backend.models; Base.metadata.create_all(bind=engine); print('Database initialized successfully')"
```

Cơ sở dữ liệu bao gồm các bảng:

| Tên bảng | Chức năng |
|---|---|
| `users` | Lưu trữ thông tin tài khoản người dùng |
| `transactions` | Lưu trữ thông tin giao dịch tài chính |
| `predictions` | Lưu trữ kết quả dự đoán |
| `analysis_batches` | Lưu trữ thông tin nhóm giao dịch, phục vụ cấu trúc phân tích theo lô |

Mật khẩu người dùng được băm trước khi lưu trữ vào cơ sở dữ liệu.

### Bước 7: Kiểm tra mô hình đã huấn luyện

Đảm bảo thư mục `models/` có đầy đủ các tập tin:

| Tập tin | Chức năng |
|---|---|
| `xgboost.pkl` | Mô hình XGBoost đã huấn luyện |
| `encoder.pkl` | Bộ mã hóa các đặc trưng phân loại |
| `xgboost_features.pkl` | Danh sách đặc trưng đầu vào của mô hình |
| `xgboost_threshold.txt` | Ngưỡng phân loại của mô hình |

Kiểm tra khả năng tải mô hình:

```bash
python -c "from app.backend.model_loader import load_xgboost_artifacts; load_xgboost_artifacts(); print('Model loaded successfully')"
```

Nếu các tập tin mô hình chưa có trong mã nguồn tải về, cần bổ sung từ bộ tài liệu bàn giao đồ án.

Người dùng không cần huấn luyện lại mô hình nếu đã có đầy đủ các tập tin trên.

### Bước 8: Khởi chạy Backend

Tại thư mục gốc của dự án, mở Terminal thứ nhất và thực hiện:

```bash
python -m uvicorn app.backend.main:app --host 127.0.0.1 --port 8000
```

Sau khi khởi chạy thành công, truy cập:

- Backend: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- Kiểm tra trạng thái: http://127.0.0.1:8000/health

Kết quả kiểm tra trạng thái:

```json
{
  "status": "healthy"
}
```

Giữ Terminal Backend hoạt động trong suốt quá trình sử dụng phần mềm.

### Bước 9: Khởi chạy Frontend

Mở Terminal thứ hai tại thư mục gốc của dự án.

Kích hoạt môi trường ảo trên Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Thiết lập địa chỉ Backend:

```powershell
$env:API_BASE_URL = "http://127.0.0.1:8000"
```

Đối với macOS hoặc Linux:

```bash
source .venv/bin/activate
export API_BASE_URL="http://127.0.0.1:8000"
```

Khởi chạy Frontend:

```bash
python -m streamlit run app/frontend/main.py
```

Sau khi khởi chạy thành công, truy cập:

http://localhost:8501

Ứng dụng sẽ hiển thị giao diện đăng nhập và đăng ký tài khoản.

## 5. Triển khai ứng dụng trực tuyến

Hệ thống được triển khai trực tuyến thông qua ba nền tảng:

| Thành phần | Nền tảng |
|---|---|
| Frontend | Streamlit Community Cloud |
| Backend | Render |
| Database | Supabase |

### 5.1. Triển khai cơ sở dữ liệu trên Supabase

1. Truy cập https://supabase.com/.
2. Tạo Project PostgreSQL.
3. Lấy thông tin kết nối cơ sở dữ liệu.
4. Cấu hình biến môi trường.
5. Khởi tạo các bảng theo hướng dẫn tại Bước 6.

### 5.2. Triển khai Backend trên Render

1. Truy cập https://render.com/.
2. Đăng nhập và kết nối tài khoản GitHub.
3. Tạo Web Service hoặc sử dụng Blueprint với tập tin `render.yaml`.
4. Lựa chọn repository `thanhhien0402/DATN_fraud`.
5. Thiết lập các thông số:

| Thông số | Giá trị |
|---|---|
| Branch | main |
| Runtime | Python |
| Python version | 3.12.9 |
| Build Command | pip install -r requirements-backend.txt |
| Start Command | uvicorn app.backend.main:app --host 0.0.0.0 --port $PORT |
| Health Check Path | /health |

6. Thiết lập các biến môi trường kết nối PostgreSQL và JWT trong Render.
7. Thực hiện Deploy.
8. Kiểm tra Backend thông qua đường dẫn được Render cung cấp.

Backend hiện tại:

https://banksim-fraud-backend.onrender.com/

### 5.3. Triển khai Frontend trên Streamlit Community Cloud

1. Truy cập https://share.streamlit.io/.
2. Đăng nhập và kết nối tài khoản GitHub.
3. Tạo ứng dụng mới.
4. Thiết lập các thông số:

| Thông số | Giá trị |
|---|---|
| Repository | thanhhien0402/DATN_fraud |
| Branch | main |
| Main file path | app/frontend/main.py |
| Python version | 3.12 |

5. Đảm bảo Streamlit nhận diện được tập tin khai báo thư viện Frontend. Khi triển khai mới, có thể tạo `app/frontend/requirements.txt` với nội dung tương ứng của `requirements-frontend.txt`.
6. Đảm bảo địa chỉ Backend trong cấu hình Frontend trỏ đến Backend đã triển khai trên Render.
7. Nhấn Deploy và chờ hệ thống hoàn tất quá trình triển khai.

Website hiện tại:

https://banksim-fraud-detection.streamlit.app/

Người dùng có thể sử dụng phần mềm trực tiếp trên trình duyệt mà không cần cài đặt Python hoặc PostgreSQL trên thiết bị cá nhân.

# PHẦN II. HƯỚNG DẪN SỬ DỤNG

## 1. Chức năng đăng ký tài khoản

Chức năng cho phép người dùng tạo tài khoản để sử dụng hệ thống.

**Các bước thực hiện:**

1. Truy cập website.
2. Chọn chức năng đăng ký tài khoản.
3. Nhập tên đăng nhập.
4. Nhập địa chỉ email.
5. Nhập mật khẩu và xác nhận mật khẩu.
6. Nhấn nút đăng ký.
7. Sau khi đăng ký thành công, chuyển sang giao diện đăng nhập.

Thông tin tài khoản được lưu trữ trong PostgreSQL. Mật khẩu được băm trước khi lưu trữ.

## 2. Chức năng đăng nhập

Chức năng xác thực tài khoản trước khi cho phép người dùng truy cập các chức năng của hệ thống.

**Các bước thực hiện:**

1. Nhập tên đăng nhập.
2. Nhập mật khẩu.
3. Nhấn nút đăng nhập.
4. Sau khi xác thực thành công, hệ thống chuyển đến trang Dashboard.

Hệ thống sử dụng JWT để xác thực các yêu cầu truy cập Backend.

## 3. Chức năng Dashboard

Chức năng cung cấp cái nhìn tổng quan về các giao dịch đã được phân tích của người dùng.

Các chỉ số thống kê bao gồm:

- Tổng số giao dịch.
- Số giao dịch nghi ngờ gian lận.
- Số giao dịch bình thường.
- Tỷ lệ giao dịch nghi ngờ gian lận.

**Các bước thực hiện:**

1. Chọn mục Dashboard trên thanh điều hướng.
2. Quan sát các chỉ số thống kê tổng hợp.
3. Quan sát biểu đồ phân bố giao dịch.
4. Quan sát biểu đồ giao dịch theo danh mục.
5. Đánh giá tình hình giao dịch dựa trên kết quả phân tích.

Các chỉ số thống kê được tổng hợp từ kết quả dự đoán của mô hình, không phải số liệu gian lận đã được xác minh trong thực tế.

## 4. Chức năng Dự đoán giao dịch

Chức năng sử dụng mô hình XGBoost đã được huấn luyện để phân loại giao dịch tài chính.

### 4.1. Thông tin đầu vào

| Thông tin | Ý nghĩa |
|---|---|
| Step | Bước thời gian của giao dịch |
| Age | Nhóm tuổi khách hàng |
| Gender | Giới tính khách hàng |
| Merchant | Mã đơn vị chấp nhận giao dịch |
| Category | Danh mục giao dịch |
| Amount | Số tiền giao dịch |

### 4.2. Các bước thực hiện

1. Chọn mục Dự đoán giao dịch trên thanh điều hướng.
2. Nhập hoặc lựa chọn thông tin khách hàng.
3. Nhập hoặc lựa chọn thông tin chi tiết giao dịch.
4. Nhấn nút thực hiện phân tích.
5. Quan sát kết quả dự đoán của mô hình.
6. Xem biểu đồ giải thích kết quả dự đoán bằng TreeSHAP.

Kết quả dự đoán được phân thành hai nhóm:

- Giao dịch bình thường.
- Giao dịch có dấu hiệu gian lận.

Hệ thống sử dụng ngưỡng phân loại 0,97 được lựa chọn trong quá trình thực nghiệm.

Thông tin giao dịch và kết quả dự đoán được lưu tự động vào cơ sở dữ liệu sau khi xử lý thành công.

### 4.3. Kiểm thử bằng giao dịch mẫu

Hệ thống cung cấp hai mẫu giao dịch trên thanh điều hướng để hỗ trợ người dùng kiểm thử nhanh.

| Thông tin | Mẫu bình thường | Mẫu gian lận |
|---|---|---|
| Step | 153 | 153 |
| Age | 26–35 tuổi | 46–55 tuổi |
| Gender | Nam | Nữ |
| Merchant | M1823072687 | M732195782 |
| Category | es_transportation | es_travel |
| Amount | 11,06 | 4.187,09 |

**Các bước thực hiện:**

1. Chọn một trong hai mẫu giao dịch.
2. Hệ thống tự động điền thông tin vào các trường dữ liệu.
3. Nhấn nút thực hiện phân tích.
4. Quan sát kết quả dự đoán và biểu đồ giải thích.

## 5. Chức năng giải thích kết quả dự đoán

Hệ thống sử dụng phương pháp TreeSHAP để giải thích kết quả dự đoán của mô hình XGBoost đối với từng giao dịch.

Các giá trị SHAP được tổng hợp theo sáu đặc trưng đầu vào ban đầu:

- Bước thời gian.
- Nhóm tuổi.
- Giới tính.
- Đơn vị chấp nhận giao dịch.
- Danh mục giao dịch.
- Số tiền giao dịch.

Kết quả được trực quan hóa bằng biểu đồ thanh hai chiều:

- Thanh màu đỏ: Đặc trưng làm tăng mức độ nghi ngờ gian lận.
- Thanh màu xanh: Đặc trưng làm giảm mức độ nghi ngờ gian lận.
- Độ dài thanh: Thể hiện độ lớn đóng góp của đặc trưng.

**Các bước thực hiện:**

1. Thực hiện dự đoán một giao dịch.
2. Quan sát biểu đồ giải thích bên dưới kết quả dự đoán.
3. Xác định các đặc trưng có mức độ ảnh hưởng lớn.
4. Nhấn Xem chi tiết để đọc nội dung giải thích bằng văn bản.
5. Quan sát kết luận của hệ thống.

Giá trị SHAP được biểu diễn trên thang log-odds, không phải phần trăm xác suất. Nội dung giải thích phản ánh mức độ đóng góp của các đặc trưng vào kết quả dự đoán của mô hình, không khẳng định nguyên nhân thực tế gây ra gian lận.

## 6. Chức năng Lịch sử giao dịch

Chức năng cho phép người dùng truy xuất các giao dịch và kết quả dự đoán đã được lưu trữ trong PostgreSQL.

**Các bước thực hiện:**

1. Chọn mục Lịch sử giao dịch trên thanh điều hướng.
2. Quan sát các chỉ số thống kê lịch sử.
3. Xem danh sách giao dịch đã thực hiện.
4. Nhập thông tin tìm kiếm theo mã giao dịch, Merchant hoặc danh mục.
5. Sử dụng bộ lọc để xem giao dịch bình thường hoặc giao dịch nghi ngờ gian lận.
6. Đối chiếu kết quả giữa các lần phân tích.

Thông tin lịch sử bao gồm:

- Mã giao dịch.
- Thời gian thực hiện.
- Bước thời gian.
- Nhóm tuổi.
- Giới tính.
- Đơn vị chấp nhận giao dịch.
- Danh mục giao dịch.
- Số tiền giao dịch.
- Mức độ rủi ro.
- Kết quả dự đoán.

Dữ liệu được lưu trữ trong cơ sở dữ liệu nên vẫn có thể truy xuất sau khi người dùng đăng xuất hoặc đóng ứng dụng.

## 7. Chức năng đăng xuất

**Các bước thực hiện:**

1. Nhấn nút Đăng xuất trên thanh điều hướng.
2. Hệ thống kết thúc phiên đăng nhập.
3. Người dùng được chuyển về giao diện đăng nhập.

Dữ liệu giao dịch đã lưu trữ không bị mất sau khi đăng xuất.

# PHẦN III. XỬ LÝ CÁC LỖI THƯỜNG GẶP

| Lỗi | Cách xử lý |
|---|---|
| Không nhận diện lệnh python | Kiểm tra cài đặt Python hoặc sử dụng lệnh py trên Windows |
| ModuleNotFoundError | Kích hoạt môi trường ảo và cài đặt đầy đủ thư viện |
| Không kết nối được PostgreSQL | Kiểm tra thông tin kết nối trong tập tin .env |
| Thiếu bảng cơ sở dữ liệu | Thực hiện lại bước khởi tạo các bảng |
| Không tìm thấy mô hình | Kiểm tra các tập tin trong thư mục models |
| Frontend không kết nối được Backend | Kiểm tra Backend và biến API_BASE_URL |
| Backend trực tuyến phản hồi chậm | Chờ dịch vụ Render khởi động lại |
| Website chưa cập nhật giao diện | Kiểm tra commit GitHub, Reboot app trên Streamlit và tải lại trình duyệt |

# PHẦN IV. HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN

## 1. Hạn chế

- Mô hình được huấn luyện trên tập dữ liệu mô phỏng BankSim.
- Kết quả dự đoán vẫn có thể xuất hiện trường hợp phân loại sai.
- Hệ thống tập trung phân tích từng giao dịch riêng lẻ.
- Chưa đánh giá khả năng vận hành trên dữ liệu giao dịch thực tế với quy mô lớn.
- Kết quả giải thích TreeSHAP không thể hiện quan hệ nhân quả.

## 2. Hướng phát triển

- Mở rộng nghiên cứu trên dữ liệu giao dịch tài chính thực tế.
- Cải thiện khả năng phát hiện giao dịch gian lận.
- Bổ sung phân tích hành vi và chuỗi giao dịch của khách hàng.
- Phát triển chức năng cảnh báo giao dịch theo thời gian thực.
- Nâng cao hiệu năng, bảo mật và khả năng mở rộng của hệ thống.

Hệ thống được xây dựng phục vụ mục đích nghiên cứu, học tập và thực nghiệm trong phạm vi đồ án tốt nghiệp. Kết quả dự đoán mang tính chất hỗ trợ phân tích, không thay thế quy trình xác minh gian lận trong thực tế.
