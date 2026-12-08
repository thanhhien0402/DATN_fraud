HƯỚNG DẪN CÀI ĐẶT VÀ SỬ DỤNG HỆ THỐNG
Đề tài: Xây dựng phần mềm phát hiện gian lận trong giao dịch tài chính bằng Machine Learning và Deep Learning.
PHẦN I. HƯỚNG DẪN CÀI ĐẶT
1. Giới thiệu hệ thống
Hệ thống hỗ trợ phát hiện giao dịch tài chính có dấu hiệu gian lận dựa trên mô hình XGBoost được huấn luyện với tập dữ liệu BankSim. Phương pháp TreeSHAP được tích hợp để giải thích mức độ đóng góp của các đặc trưng vào kết quả dự đoán.

Ứng dụng sử dụng Python, Streamlit để xây dựng giao diện, FastAPI để cung cấp API và PostgreSQL để lưu trữ tài khoản, giao dịch và kết quả dự đoán.
2. Yêu cầu môi trường
Thành phần	Yêu cầu
Hệ điều hành	Windows (hướng dẫn sử dụng PowerShell)
Ngôn ngữ lập trình	Python 3.12.9
Công cụ lập trình	Visual Studio Code hoặc trình soạn thảo tương đương
Quản lý mã nguồn	Git
Cơ sở dữ liệu	PostgreSQL hoặc Supabase
Trình duyệt	Chrome hoặc Edge
Kết nối Internet	Cần khi tải mã nguồn, cài thư viện hoặc sử dụng dịch vụ trực tuyến


3. Cấu trúc thư mục triển khai
Các thành phần chính phục vụ vận hành:
DATN_fraud/
├── app/
│   ├── backend/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── model_loader.py
│   │   ├── preprocessing.py
│   │   ├── prediction_service.py
│   │   ├── explanation_service.py
│   │   └── routes/
│   └── frontend/
│       ├── main.py
│       ├── api/
│       └── views/predict.py
├── models/
│   ├── xgboost.pkl
│   ├── encoder.pkl
│   ├── xgboost_features.pkl
│   └── xgboost_threshold.txt
├── requirements-backend.txt
├── requirements-frontend.txt
├── render.yaml
└── .gitignore
- app/backend/: Xử lý xác thực, dữ liệu, dự đoán và giải thích kết quả.
- app/frontend/: Giao diện và kết nối API.
- models/: Các tệp mô hình và tiền xử lý cần thiết để dự đoán.
- Hai tệp requirements-*.txt: Danh sách thư viện phục vụ vận hành.
- render.yaml: Cấu hình triển khai Backend trên Render.
4. Các bước cài đặt hệ thống
Bước 1: Tải mã nguồn
Repository: https://github.com/thanhhien0402/DATN_fraud
git clone https://github.com/thanhhien0402/DATN_fraud.git
cd DATN_fraud
Bước 2: Tạo môi trường ảo Python
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
Nếu PowerShell không cho phép kích hoạt môi trường, có thể sử dụng trực tiếp .\.venv\Scripts\python.exe thay cho python trong các lệnh tiếp theo.
Bước 3: Cài đặt các thư viện
python -m pip install -r requirements-backend.txt
python -m pip install -r requirements-frontend.txt
python -m pip check
Thư viện	Phiên bản theo cấu hình dự án	Chức năng
Streamlit	1.67.0	Xây dựng giao diện
FastAPI	0.162.3	Xây dựng API
Uvicorn	0.54.0	Khởi chạy Backend
Pandas	3.1.1	Xử lý dữ liệu
NumPy	2.5.4	Tính toán
Plotly	7.1.0	Trực quan hóa
Scikit-learn	1.9.1	Tiền xử lý và học máy
XGBoost	3.4.1	Dự đoán và tính TreeSHAP
Joblib	1.6.0	Đọc mô hình
SQLAlchemy	2.1.8	Thao tác cơ sở dữ liệu
Psycopg	3.3.8	Kết nối PostgreSQL


Bước 4: Chuẩn bị cơ sở dữ liệu
Cách 1: PostgreSQL trên máy tính cá nhân

Cài PostgreSQL và pgAdmin 4, kết nối máy chủ và tạo cơ sở dữ liệu mới tên banksim_fraud.

Cách 2: PostgreSQL trực tuyến trên Supabase

Truy cập https://supabase.com/, tạo project riêng và lấy thông tin kết nối PostgreSQL tại mục Connect. Có thể sử dụng Session pooler nếu máy không hỗ trợ kết nối trực tiếp. Sử dụng đúng host, port, database và username do Supabase cung cấp.

Không sử dụng thông tin đăng nhập cơ sở dữ liệu sản xuất của tác giả để cài đặt thử nghiệm.
Bước 5: Cấu hình biến môi trường
Tạo file .env tại thư mục gốc dự án. Ví dụ cho PostgreSQL local:
DB_HOST=localhost
DB_PORT=5432
DB_NAME=banksim_fraud
DB_USER=postgres
DB_PASSWORD=THAY_BANG_MAT_KHAU_CUA_BAN
JWT_SECRET_KEY=THAY_BANG_KHOA_BI_MAT_NGAU_NHIEN
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
Tạo khóa JWT ngẫu nhiên bằng lệnh:
python -c "import secrets; print(secrets.token_hex(32))"
Nếu sử dụng Supabase, thay các biến DB_* bằng thông tin của project riêng. Không công khai .env trên GitHub.

Kiểm tra kết nối:
python -c "from app.backend.database import test_connection; test_connection()"
Khởi tạo các bảng trên cơ sở dữ liệu mới từ khai báo SQLAlchemy hiện có:
python -c "from app.backend.database import Base, engine; import app.backend.models; Base.metadata.create_all(bind=engine)"
Bảng	Chức năng
users	Lưu tài khoản người dùng
transactions	Lưu thông tin giao dịch
predictions	Lưu kết quả dự đoán
analysis_batches	Lưu thông tin lô phân tích theo thiết kế cơ sở dữ liệu


Lệnh khởi tạo trên không thay thế quy trình migration cho cơ sở dữ liệu đã tồn tại. Bảng lô phân tích không đồng nghĩa với việc giao diện đã hỗ trợ tải CSV.
Bước 6: Kiểm tra mô hình
Get-Item models/xgboost.pkl, models/encoder.pkl, models/xgboost_features.pkl, models/xgboost_threshold.txt
python -c "from app.backend.model_loader import load_xgboost_artifacts; m,e,f,t=load_xgboost_artifacts(); print(len(f),t)"
Kỳ vọng 79 đặc trưng và ngưỡng xấp xỉ 0,97. Nếu thiếu file, cần lấy đúng bộ mô hình đã huấn luyện từ bộ bàn giao trước khi tiếp tục. Không cần huấn luyện lại nếu đã có đầy đủ các tệp tương thích. Dữ liệu BankSim gốc và dữ liệu đã xử lý không được đưa lên GitHub theo cấu hình .gitignore.
Bước 7: Khởi chạy Backend
Tại Terminal thứ nhất, trong thư mục gốc và môi trường ảo:
python -m uvicorn app.backend.main:app --host 127.0.0.1 --port 8000
Kiểm tra http://127.0.0.1:8000/health (kỳ vọng {"status":"healthy"}) và http://127.0.0.1:8000/docs để xem API. Health check không thay thế kiểm tra kết nối cơ sở dữ liệu ở bước 5.
Bước 8: Khởi chạy Frontend
Mở Terminal thứ hai tại thư mục gốc:
.\.venv\Scripts\Activate.ps1
$env:API_BASE_URL = "http://127.0.0.1:8000"
python -m streamlit run app/frontend/main.py
Truy cập http://localhost:8501. Giữ cả hai Terminal hoạt động trong quá trình sử dụng.
5. Triển khai ứng dụng trực tuyến
Hệ thống được triển khai với Frontend trên Streamlit Community Cloud, Backend trên Render và PostgreSQL trên Supabase.
- Website: https://banksim-fraud-detection.streamlit.app/
- Backend: https://banksim-fraud-backend.onrender.com
- API: https://banksim-fraud-backend.onrender.com/docs
Để triển khai bản riêng, tạo PostgreSQL trên Supabase và khởi tạo bảng theo bước 5. Trên Render, kết nối repository và sử dụng cấu hình render.yaml, cung cấp các biến môi trường cơ sở dữ liệu và JWT của bản triển khai riêng. Kiểm tra API trước khi triển khai Frontend.

Trên Streamlit Community Cloud, kết nối repository, chọn nhánh main, file chạy app/frontend/main.py, Python 3.12. Đảm bảo dịch vụ nhận diện danh sách thư viện Frontend (nếu cần, cung cấp requirements.txt chứa nội dung requirements-frontend.txt tại vị trí được Streamlit hỗ trợ). Khi triển khai Backend riêng, cần cấu hình API_BASE_URL trỏ tới URL Backend riêng và bảo đảm biến này được ứng dụng đọc từ môi trường chạy. Không mặc định sử dụng Backend của tác giả cho bản triển khai riêng.

Người dùng chỉ muốn trải nghiệm website hiện có không cần cài đặt Python hoặc PostgreSQL.
PHẦN II. HƯỚNG DẪN SỬ DỤNG
1. Đăng ký và đăng nhập
1. Truy cập website hoặc địa chỉ localhost.
2. Chọn đăng ký, nhập tên tài khoản, email, mật khẩu và xác nhận mật khẩu.
3. Sau khi đăng ký thành công, đăng nhập bằng tài khoản vừa tạo.
4. Sử dụng thanh điều hướng để chuyển giữa Dashboard, Dự đoán giao dịch và Lịch sử giao dịch.
2. Chức năng Dashboard
1. Chọn Dashboard trên thanh điều hướng.
2. Quan sát tổng số giao dịch, số giao dịch nghi ngờ, số giao dịch bình thường và tỷ lệ nghi ngờ.
3. Quan sát biểu đồ phân bố giao dịch và biểu đồ giao dịch theo danh mục.
Các chỉ số phản ánh lịch sử dự đoán của tài khoản, không phải số vụ gian lận đã được xác minh.
3. Chức năng Dự đoán giao dịch
1. Chọn Dự đoán giao dịch.
2. Nhập hoặc lựa chọn các thông tin sau:
Thông tin	Ý nghĩa
Step	Bước thời gian trong dữ liệu BankSim
Nhóm tuổi	Nhóm tuổi khách hàng
Giới tính	Giới tính khách hàng
Merchant	Mã đơn vị chấp nhận giao dịch
Số tiền	Giá trị giao dịch
Danh mục	Loại giao dịch


3. Nhấn nút phân tích giao dịch.
4. Quan sát kết quả: Giao dịch bình thường hoặc Giao dịch có dấu hiệu gian lận.
Có thể sử dụng hai mẫu kiểm thử trên Sidebar để điền nhanh thông tin. Kết quả dự đoán được lưu vào lịch sử khi xử lý thành công.
4. Chức năng giải thích kết quả dự đoán
Sau khi dự đoán, hệ thống hiển thị biểu đồ TreeSHAP cho sáu nhóm đặc trưng đầu vào.
- Thanh màu đỏ: Đặc trưng làm tăng điểm dự đoán gian lận.
- Thanh màu xanh lá: Đặc trưng làm giảm điểm dự đoán gian lận.
- Độ dài thanh: Độ lớn đóng góp trên cùng thang đo của giao dịch.
Chọn Xem chi tiết để đọc phần diễn giải các yếu tố tăng, giảm mức độ nghi ngờ và kết luận của hệ thống. Giá trị SHAP được biểu diễn trên thang log-odds, không phải phần trăm xác suất và không chứng minh quan hệ nhân quả.
5. Chức năng Lịch sử giao dịch
1. Chọn Lịch sử giao dịch.
2. Xem các chỉ số tổng hợp và danh sách giao dịch đã phân tích.
3. Sử dụng ô tìm kiếm hoặc bộ lọc kết quả để tra cứu.
4. Đối chiếu thông tin giao dịch, mức độ rủi ro và kết quả dự đoán.
Dữ liệu được lưu trong PostgreSQL và có thể truy xuất lại sau khi đăng nhập.
6. Đăng xuất
Nhấn nút đăng xuất trên Sidebar để kết thúc phiên sử dụng.
7. Kiểm thử cơ bản
Nội dung	Kết quả mong đợi
Đăng ký và đăng nhập	Truy cập được hệ thống bằng tài khoản hợp lệ
Mẫu giao dịch bình thường	Hiển thị kết quả bình thường
Mẫu giao dịch gian lận	Hiển thị kết quả nghi ngờ gian lận
TreeSHAP	Hiển thị biểu đồ và phần diễn giải
Lịch sử	Xuất hiện giao dịch vừa phân tích
Dashboard	Cập nhật chỉ số theo lịch sử
Đăng xuất	Trở về màn hình xác thực


Kết quả dự đoán mang tính hỗ trợ đánh giá rủi ro. Mô hình được huấn luyện trên dữ liệu mô phỏng, không bảo đảm phát hiện mọi giao dịch gian lận thực tế.
