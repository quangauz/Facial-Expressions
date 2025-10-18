from google.colab import files
import cv2
import mediapipe as mp
from google.colab.patches import cv2_imshow

# --- Bước 1: Tải ảnh từ máy ---
uploaded = files.upload()
image_path = list(uploaded.keys())[0]

# --- Bước 2: Khởi tạo FaceMesh và Drawing Utils ---
mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

# --- Bước 3: Đọc ảnh ---
frame = cv2.imread(image_path)

# Tạo một bản sao của ảnh để vẽ lên
annotated_image = frame.copy()

with mp_face_mesh.FaceMesh(
    static_image_mode=True,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5
) as face_mesh:

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = face_mesh.process(rgb)

    if result.multi_face_landmarks:
        for face_landmarks in result.multi_face_landmarks:
            # Sử dụng drawing_utils để vẽ toàn bộ FaceMesh
            mp_drawing.draw_landmarks(
                image=annotated_image,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_TESSELATION, # Vẽ các đường nối lưới
                landmark_drawing_spec=None, # Mặc định là chấm nhỏ
                connection_drawing_spec=mp_drawing_styles
                .get_default_face_mesh_tesselation_style()) # Kiểu đường nối mặc định
            mp_drawing.draw_landmarks(
                image=annotated_image,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_CONTOURS, # Vẽ các đường viền quan trọng (mắt, môi, lông mày)
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing_styles
                .get_default_face_mesh_contours_style())
            mp_drawing.draw_landmarks(
                image=annotated_image,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_IRISES, # Vẽ mống mắt
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_drawing_styles
                .get_default_face_mesh_iris_connections_style())

    else:
        print("Không phát hiện khuôn mặt trong ảnh!")

# --- Bước 4: Hiển thị ảnh kết quả ---
cv2_imshow(annotated_image)
cv2.waitKey(0)
cv2.destroyAllWindows()