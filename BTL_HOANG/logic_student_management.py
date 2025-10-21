import sqlite3
import cv2
from PyQt5.QtWidgets import QMainWindow, QMessageBox,QFileDialog
from ui_student_management import Ui_StudentManagementWindow
from datetime import datetime
import os

class StudentManagementLogic(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_StudentManagementWindow()
        self.ui.setupUi(self)

        self.ui.capture_photo_button.clicked.connect(self.capture_photo)
        self.ui.select_image_button.clicked.connect(self.select_image_from_folder)
        
        self.conn = sqlite3.connect('face_recognition.db')
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS faces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                descriptor BLOB
            )
        """)
        self.conn.commit()
    
    
    def select_image_from_folder(self):
            """Chọn ảnh từ thư mục và nhận diện khuôn mặt trong ảnh đó."""
            file_dialog = QFileDialog()
            file_dialog.setFileMode(QFileDialog.ExistingFiles)
            file_dialog.setNameFilter("Images (*.png *.xpm *.jpg *.jpeg)")
            file_dialog.setViewMode(QFileDialog.List)

            if file_dialog.exec_():
                selected_files = file_dialog.selectedFiles()
                if selected_files:
                    image_path = selected_files[0]
                    self.recognize_face_from_image(image_path)

    def recognize_face_from_image(self, image_path):
        name = self.ui.name_text_edit.toPlainText().strip()
        if not name:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập tên sinh viên.")
            return

        frame = cv2.imread(image_path)

        if frame is None:
            QMessageBox.warning(self, "Error", "Không thể đọc ảnh từ file.")
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) == 0:
            QMessageBox.warning(self, "Error", "Không tìm thấy khuôn mặt trong ảnh.")
            return

        sift = cv2.SIFT_create()

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
            face_region = gray[y:y + h, x:x + w]

            keypoints, descriptors = sift.detectAndCompute(face_region, None)
            if descriptors is not None and len(keypoints) > 10:
                face_with_rectangle = frame.copy()
                cv2.rectangle(face_with_rectangle, (x, y), (x + w, y + h), (0, 255, 0), 3)
                cv2.imshow('Recognized Face', face_with_rectangle)

                QMessageBox.information(self, "Thông báo", "Nhấn phím Enter để lưu ảnh.")
                while True:
                    if cv2.waitKey(1) & 0xFF == ord('\r'):
                        save_dir = "BTL_HOANG/assets/photos"
                        os.makedirs(save_dir, exist_ok=True)

                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                        file_name = f"{name}_{timestamp}.jpg"
                        save_path = os.path.join(save_dir, file_name)

                        cv2.imwrite(save_path, frame)
                        QMessageBox.information(self, "Thành công", f"Ảnh của {name} đã được lưu tại: {save_path}")

                        # Lưu SIFT descriptors vào database
                        self.save_student_to_db(name, frame, descriptors.tobytes())
                        QMessageBox.information(self, "Thành công", f"Dữ liệu khuôn mặt của {name} đã được lưu.")
                        break

                cv2.destroyWindow('Recognized Face')
                break  
            
    def capture_photo(self):
        """Bật camera để chụp ảnh sinh viên, lấy đặc trưng khuôn mặt và lưu ảnh vào folder."""
        name = self.ui.name_text_edit.toPlainText().strip()
        if not name:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập tên sinh viên.")
            return

        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            QMessageBox.warning(self, "Error", "Cannot open the camera.")
            return

        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        sift = cv2.SIFT_create()

        QMessageBox.information(self, "Thông báo", "Nhấn phím Space để chụp ảnh và enter để lưu ảnh.")

        while True:
            ret, frame = cap.read()
            if not ret:
                QMessageBox.warning(self, "Error", "Cannot read from the camera.")
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            # Tính tâm khung hình
            frame_center_x = frame.shape[1] // 2
            frame_center_y = frame.shape[0] // 2
            closest_face = None
            min_distance = float('inf')

            for (x, y, w, h) in faces:
                face_center_x = x + w // 2
                face_center_y = y + h // 2
                distance = ((face_center_x - frame_center_x) ** 2 + (face_center_y - frame_center_y) ** 2) ** 0.5

                if distance < min_distance:
                    min_distance = distance
                    closest_face = (x, y, w, h)

            if closest_face:
                (x, y, w, h) = closest_face
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

            cv2.imshow('Capture Student Photo', frame)

            if cv2.waitKey(1) & 0xFF == ord(' '):
                if closest_face:
                    (x, y, w, h) = closest_face
                    face_region = gray[y:y + h, x:x + w]

                    # Extract SIFT features
                    keypoints, descriptors = sift.detectAndCompute(face_region, None)
                    if descriptors is not None and len(keypoints) > 10:
                        # Hiển thị cửa sổ nhỏ với khuôn mặt đã chụp
                        face_with_rectangle = frame.copy()
                        cv2.rectangle(face_with_rectangle, (x, y), (x + w, y + h), (0, 255, 0), 3)
                        cv2.imshow('Captured Face', face_with_rectangle)

                        # Chờ người dùng ấn Enter để lưu
                        while True:
                            if cv2.waitKey(1) & 0xFF == ord('\r'):  # Enter key
                                # Tạo đường dẫn folder nếu chưa tồn tại
                                save_dir = "BTL_HOANG/assets/photos"
                                os.makedirs(save_dir, exist_ok=True)

                                # Tên file ảnh là tên sinh viên + thời gian hiện tại
                                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                                file_name = f"{name}_{timestamp}.jpg"
                                save_path = os.path.join(save_dir, file_name)

                                # Lưu ảnh
                                cv2.imwrite(save_path, frame)
                                QMessageBox.information(self, "Thành công", f"Ảnh của {name} đã được lưu tại: {save_path}")

                                # Save SIFT descriptors vào database
                                self.save_student_to_db(name, frame, descriptors.tobytes())
                                QMessageBox.information(self, "Thành công", f"Dữ liệu khuôn mặt của {name} đã được lưu.")
                                break

                        cv2.destroyWindow('Captured Face')
                        break

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

    

    def save_student_to_db(self, name, photo, descriptors):
        """Lưu thông tin sinh viên vào bảng faces trong database SQLite."""
        self.cursor.execute("INSERT INTO faces (name, descriptor) VALUES (?, ?)", 
                            (name, descriptors))
        self.conn.commit()
