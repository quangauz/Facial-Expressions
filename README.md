# Nhận diện đặc điểm khuôn mặt với MediaPipe FaceMesh
Dự án này sử dụng thư viện MediaPipe FaceMesh của Google để nhận diện và đánh dấu các đặc điểm chính trên khuôn mặt như mắt và môi trong một hình ảnh.
## Tính năng
- Tải ảnh từ máy tính (dành cho môi trường Google Colab).
- Sử dụng MediaPipe FaceMesh để phát hiện khuôn mặt và 468 điểm mốc (landmarks).
- Đánh dấu cụ thể các điểm mốc của mắt trái, mắt phải và môi bằng các màu khác nhau.
- Hiển thị ảnh kết quả với các điểm mốc đã được vẽ.
## Yêu cầu
- Python 3.x
- OpenCV (`pip install opencv-python`)
- mediapipe
- google.colab (để tải file và hiển thị ảnh)
## Cài đặt
1. Mở Colab hoặc terminal để cài thư viện 
2. Install dependencies:
   ```bash
   pip install opencv-python mediapipe
   ```
3. Copy main.py và chạy

## Giải thích mã nguồn
- Tải ảnh: files.upload() được sử dụng để tương tác với môi trường Colab, cho phép bạn chọn file từ máy cục bộ.
- Khởi tạo FaceMesh:  
  `mp.solutions.face_mesh.FaceMesh` khởi tạo mô hình nhận diện lưới khuôn mặt.
  `static_image_mode=True` Cho biết bạn đang xử lý ảnh tĩnh (không phải video stream).
  `max_num_faces=1` Chỉ tìm kiếm một khuôn mặt trong ảnh.
  `refine_landmarks=True` Sử dụng mô hình thứ cấp để tinh chỉnh vị trí các điểm mốc, đặc biệt là quanh mắt và môi.
  `min_detection_confidence=0.5` Ngưỡng tin cậy tối thiểu để phát hiện khuôn mặt.
- Xử lý ảnh:
  `cv2.imread()` Đọc ảnh từ đường dẫn.
  `cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)` Chuyển đổi ảnh từ định dạng BGR (OpenCV) sang RGB (MediaPipe yêu cầu).
  `face_mesh.process(rgb)` Thực hiện quá trình nhận diện FaceMesh.
- Hiển thị kết quả: cv2_imshow(annotated_image) được sử dụng để hiển thị ảnh trong Google Colab.
## Khắc phục sự cố
- "Không phát hiện khuôn mặt trong ảnh!": Đảm bảo ảnh bạn tải lên có chứa một khuôn mặt rõ ràng và không bị che khuất quá nhiều.
- "Không thể đọc ảnh từ đường dẫn...": Kiểm tra xem file bạn tải lên có phải là file ảnh hợp lệ (.jpg, .png, v.v.) và tên file có chính xác không.
- Các điểm mốc không hiển thị rõ ràng: Thử tăng bán kính của chấm tròn trong cv2.circle() (ví dụ: từ 1 lên 2 hoặc 3).
## Đóng góp
Bạn có thể cải tiến dự án này bằng cách:
  - Thêm khả năng xử lý nhiều khuôn mặt.
  - Thêm khả năng xử lý video stream.
  - Phân tích các đặc điểm khác như lông mày, mũi, v.v.
  - Sử dụng các kiểu vẽ khác nhau (ví dụ: vẽ đường nối các điểm mốc thay vì chỉ chấm tròn).
  - Tính toán các số liệu từ các điểm mốc (ví dụ: khoảng cách giữa hai mắt, độ mở của miệng).

