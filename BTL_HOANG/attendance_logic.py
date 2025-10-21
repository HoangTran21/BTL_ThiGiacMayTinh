import sys
import cv2
import numpy as np
import sqlite3
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from PyQt5.QtCore import QTimer
from PyQt5.QtGui import QImage, QPixmap
from attendance import Ui_Attendance
import datetime

class Attendance_Logic(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Attendance()
        self.ui.setupUi(self)
        self.ui.open_camera_button.clicked.connect(self.open_camera)
        self.ui.close_camera_button.clicked.connect(self.close_camera)
        self.ui.save_attendance_button.clicked.connect(self.save_attendance)

        self.cap = None
        self.timer = None

        self.conn = sqlite3.connect('face_recognition.db')
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS faces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                descriptor BLOB
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                student_name TEXT,
                attendance_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS reset_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                last_reset_date DATE
            )
        """)

        self.conn.commit()
        
        self.reset_if_new_day()

    def reset_if_new_day(self):
        # Lấy ngày hôm nay
        today = datetime.date.today()

        # Kiểm tra ngày reset cuối cùng
        self.cursor.execute("SELECT last_reset_date FROM reset_log ORDER BY id DESC LIMIT 1")
        result = self.cursor.fetchone()

        if result is None or result[0] != str(today):
            # Reset attendance
            self.cursor.execute("DELETE FROM attendance")
            self.conn.commit()

            # Cập nhật ngày reset cuối cùng
            self.cursor.execute("INSERT INTO reset_log (last_reset_date) VALUES (?)", (today,))
            self.conn.commit()
            print("Bảng điểm danh được reset mỗi ngày.")    
    
    def open_camera(self):
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            QMessageBox.warning(self, "Error", "Không thể mở camera!")
            return
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)  # Cập nhật mỗi 30ms (khoảng 33 FPS)
        self.recognize_face()

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            resized_frame = cv2.resize(rgb_frame, (350, 350))

            height, width, channel = resized_frame.shape
            step = channel * width
            qimg = QImage(resized_frame.data, width, height, step, QImage.Format_RGB888)

            self.ui.image_preview_label.setPixmap(QPixmap.fromImage(qimg))

    def close_camera(self):
        if self.cap and self.cap.isOpened():
            self.timer.stop()
            self.cap.release()
            cv2.destroyAllWindows() 
            self.ui.image_preview_label.clear()
            QMessageBox.information(self, "Camera", "Camera đóng thành công.")
        else:
            QMessageBox.warning(self, "Camera", "Camera đang không mở.")

    def recognize_face(self):
        if not self.cap:
            QMessageBox.warning(self, "Error", "Camera không hoạt động.")
            return

        sift = cv2.SIFT_create()
        bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)

        self.cursor.execute("SELECT id, name, descriptor FROM faces")
        rows = self.cursor.fetchall()

        stored_faces = [
            (row[0], row[1], np.frombuffer(row[2], dtype=np.float32).reshape(-1, 128))
            for row in rows
        ]

        if not stored_faces:
            QMessageBox.warning(self, "Error", "No faces found in the database.")
            return

        while True:
            ret, frame = self.cap.read()
            if not ret:
                QMessageBox.critical(self, "Error", "Unable to read from camera.")
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            faces = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml") \
                .detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

            if len(faces) == 0:
                print("No faces detected.")
                continue

            for (x, y, w, h) in faces:
                face_region = gray[y:y + h, x:x + w]
                face_region = cv2.resize(face_region, (160, 160))
                face_region = cv2.equalizeHist(face_region)

                keypoints, descriptors = sift.detectAndCompute(face_region, None)

                if descriptors is None or len(keypoints) < 10:
                    print("No descriptors found or not enough keypoints.")
                    continue

                best_match = None
                best_score = 0

                for student_id, student_name, stored_descriptors in stored_faces:
                    matches = bf.knnMatch(descriptors, stored_descriptors, k=2)
                    good_matches = [m for m, n in matches if m.distance < 0.75 * n.distance]

                    if len(good_matches) > best_score:
                        best_score = len(good_matches)
                        best_match = (student_id, student_name)

                if best_match and best_score > 10:
                    student_id, student_name = best_match
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                    # Hiển thị số lượng descriptors và tổng matches
                    print(f"Tên: {student_name}, Số lượng descriptors: {len(descriptors)}, Tổng matches: {best_score}")

                    self.ui.student_id_input.setPlainText(str(student_id))
                    self.ui.student_name_input.setPlainText(student_name)

                    padding = 0.3
                    x_padding = int(w * padding)
                    y_padding = int(h * padding)

                    x_start = max(x - x_padding, 0)
                    y_start = max(y - y_padding, 0)
                    x_end = min(x + w + x_padding, frame.shape[1])
                    y_end = min(y + h + y_padding, frame.shape[0])

                    recognized_face = frame[y_start:y_end, x_start:x_end]

                    recognized_face_rgb = cv2.cvtColor(recognized_face, cv2.COLOR_BGR2RGB)
                    recognized_face_resized = cv2.resize(recognized_face_rgb, (160, 160))
                    height, width, channel = recognized_face_resized.shape
                    step = channel * width
                    qimg = QImage(recognized_face_resized.data, width, height, step, QImage.Format_RGB888)

                    self.ui.student_image_label.setPixmap(QPixmap.fromImage(qimg))

                    QMessageBox.information(self, "Điểm danh thành công", f"Sinh viên: {student_name}")
                    return

            cv2.imshow("Face Recognition", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()


    def save_attendance(self):
        student_id = self.ui.student_id_input.toPlainText()
        student_name = self.ui.student_name_input.toPlainText()

        if not student_id or not student_name:
            QMessageBox.warning(self, "Error", "Please ensure that both Student ID and Name are filled.")
            return

        try:
            # Kiểm tra xem sinh viên đã được điểm danh chưa
            self.cursor.execute("""
                SELECT COUNT(*) FROM attendance WHERE student_id = ?
            """, (student_id,))
            count = self.cursor.fetchone()[0]

            if count > 0:
                QMessageBox.information(self, "Thông báo", f"Sinh viên {student_name} đã được điểm danh trước đó.")
            else:
                # Lưu thông tin điểm danh
                self.cursor.execute("""
                    INSERT INTO attendance (student_id, student_name)
                    VALUES (?, ?)
                """, (student_id, student_name))
                self.conn.commit()

                QMessageBox.information(self, "Thành công", f"Điểm danh của {student_name} đã được lưu.")
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Lỗi", f"Đã xảy ra lỗi khi lưu: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Attendance_Logic()
    window.show()
    sys.exit(app.exec_())


# import sys
# import cv2
# import numpy as np
# import sqlite3
# from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
# from PyQt5.QtCore import QTimer
# from PyQt5.QtGui import QImage, QPixmap
# from attendance import Ui_Attendance
# import datetime

# class Attendance_Logic(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.ui = Ui_Attendance()
#         self.ui.setupUi(self)
#         self.ui.open_camera_button.clicked.connect(self.open_camera)
#         self.ui.close_camera_button.clicked.connect(self.close_camera)
#         self.ui.save_attendance_button.clicked.connect(self.save_attendance)

#         self.cap = None
#         self.timer = None

#         self.conn = sqlite3.connect('face_recognition.db')
#         self.cursor = self.conn.cursor()

#         self.cursor.execute("""
#             CREATE TABLE IF NOT EXISTS faces (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 name TEXT,
#                 descriptor BLOB
#             )
#         """)

#         self.cursor.execute("""
#             CREATE TABLE IF NOT EXISTS attendance (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 student_id INTEGER,
#                 student_name TEXT,
#                 attendance_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#             )
#         """)
#         self.cursor.execute("""
#             CREATE TABLE IF NOT EXISTS reset_log (
#                 id INTEGER PRIMARY KEY AUTOINCREMENT,
#                 last_reset_date DATE
#             )
#         """)

#         self.conn.commit()
        
#         self.reset_if_new_day()

#     def reset_if_new_day(self):
#         today = datetime.date.today()
#         self.cursor.execute("SELECT last_reset_date FROM reset_log ORDER BY id DESC LIMIT 1")
#         result = self.cursor.fetchone()

#         if result is None or result[0] != str(today):
#             self.cursor.execute("DELETE FROM attendance")
#             self.conn.commit()

#             self.cursor.execute("INSERT INTO reset_log (last_reset_date) VALUES (?)", (today,))
#             self.conn.commit()
#             print("Bảng điểm danh được reset mỗi ngày.")    
    
#     def open_camera(self):
#         self.cap = cv2.VideoCapture(0)
#         if not self.cap.isOpened():
#             QMessageBox.warning(self, "Error", "Không thể mở camera!")
#             return
#         self.timer = QTimer(self)
#         self.timer.timeout.connect(self.update_frame)
#         self.timer.start(30)

#     def update_frame(self):
#         ret, frame = self.cap.read()
#         if ret:
#             rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#             resized_frame = cv2.resize(rgb_frame, (350, 350))

#             height, width, channel = resized_frame.shape
#             step = channel * width
#             qimg = QImage(resized_frame.data, width, height, step, QImage.Format_RGB888)
#             self.ui.image_preview_label.setPixmap(QPixmap.fromImage(qimg))

#             self.recognize_face(frame)

#     def close_camera(self):
#         if self.cap and self.cap.isOpened():
#             self.timer.stop()
#             self.cap.release()
#             cv2.destroyAllWindows() 
#             self.ui.image_preview_label.clear()
#             QMessageBox.information(self, "Camera", "Camera đóng thành công.")
#         else:
#             QMessageBox.warning(self, "Camera", "Camera đang không mở.")

#     def recognize_face(self, frame):
#         sift = cv2.SIFT_create()
#         bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)

#         self.cursor.execute("SELECT id, name, descriptor FROM faces")
#         rows = self.cursor.fetchall()

#         stored_faces = [
#             (row[0], row[1], np.frombuffer(row[2], dtype=np.float32).reshape(-1, 128))
#             for row in rows
#         ]

#         if not stored_faces:
#             return

#         gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

#         faces = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml") \
#             .detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

#         for (x, y, w, h) in faces:
#             face_region = gray[y:y + h, x:x + w]
#             face_region = cv2.resize(face_region, (160, 160))
#             face_region = cv2.equalizeHist(face_region)

#             keypoints, descriptors = sift.detectAndCompute(face_region, None)

#             if descriptors is None or len(keypoints) < 10:
#                 continue

#             best_match = None
#             best_score = 0

#             for student_id, student_name, stored_descriptors in stored_faces:
#                 matches = bf.knnMatch(descriptors, stored_descriptors, k=2)
#                 good_matches = [m for m, n in matches if m.distance < 0.75 * n.distance]

#                 if len(good_matches) > best_score:
#                     best_score = len(good_matches)
#                     best_match = (student_id, student_name)

#             if best_match and best_score > 11:
#                 student_id, student_name = best_match
#                 cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
#                 self.ui.student_id_input.setPlainText(str(student_id))
#                 self.ui.student_name_input.setPlainText(student_name)

#                 recognized_face_rgb = cv2.cvtColor(frame[y:y+h, x:x+w], cv2.COLOR_BGR2RGB)
#                 recognized_face_resized = cv2.resize(recognized_face_rgb, (160, 160))
#                 height, width, channel = recognized_face_resized.shape
#                 step = channel * width
#                 qimg = QImage(recognized_face_resized.data, width, height, step, QImage.Format_RGB888)

#                 self.ui.student_image_label.setPixmap(QPixmap.fromImage(qimg))

#     def save_attendance(self):
#         student_id = self.ui.student_id_input.toPlainText()
#         student_name = self.ui.student_name_input.toPlainText()

#         if not student_id or not student_name:
#             QMessageBox.warning(self, "Error", "Please ensure that both Student ID and Name are filled.")
#             return

#         try:
#             self.cursor.execute("SELECT COUNT(*) FROM attendance WHERE student_id = ?", (student_id,))
#             count = self.cursor.fetchone()[0]

#             if count > 0:
#                 QMessageBox.information(self, "Thông báo", f"Sinh viên {student_name} đã được điểm danh trước đó.")
#             else:
#                 self.cursor.execute("INSERT INTO attendance (student_id, student_name) VALUES (?, ?)", (student_id, student_name))
#                 self.conn.commit()
#                 QMessageBox.information(self, "Thành công", f"Điểm danh của {student_name} đã được lưu.")
#         except sqlite3.Error as e:
#             QMessageBox.critical(self, "Lỗi", f"Đã xảy ra lỗi khi lưu: {e}")

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = Attendance_Logic()
#     window.show()
#     sys.exit(app.exec_())
