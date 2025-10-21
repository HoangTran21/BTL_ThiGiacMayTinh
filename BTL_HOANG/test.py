import cv2
import os
from datetime import datetime
from tkinter import Tk, filedialog, messagebox

class FaceRecognition:
    def select_folder_and_process_images(self):
        root = Tk()
        root.withdraw()
        folder_path = filedialog.askdirectory(title="Chọn thư mục chứa ảnh")
        
        if folder_path:
            save_dir = "BTL_HOANG/assets/result"
            os.makedirs(save_dir, exist_ok=True)

            for file_name in os.listdir(folder_path):
                if file_name.lower().endswith(('png', 'jpg', 'jpeg', 'xpm')):
                    image_path = os.path.join(folder_path, file_name)
                    self.recognize_and_save_features(image_path, save_dir)

    def recognize_and_save_features(self, image_path, save_dir):
        frame = cv2.imread(image_path)
        if frame is None:
            messagebox.showwarning("Lỗi", f"Không thể đọc ảnh: {image_path}")
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        if len(faces) == 0:
            messagebox.showwarning("Lỗi", f"Không tìm thấy khuôn mặt trong ảnh: {image_path}")
            return

        sift = cv2.SIFT_create()
        for (x, y, w, h) in faces:
            face_region = gray[y:y + h, x:x + w]
            keypoints, descriptors = sift.detectAndCompute(face_region, None)
            
            if descriptors is not None and len(keypoints) > 10:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
                
                result_image_path = os.path.join(save_dir, f"{os.path.basename(image_path)}")
                cv2.imwrite(result_image_path, frame)
                print(f"Đã lưu ảnh tại: {result_image_path}")

                # Save features (keypoints and descriptors) to a text file
                text_file_path = os.path.join(save_dir, f"{os.path.splitext(os.path.basename(image_path))[0]}_features.txt")
                with open(text_file_path, 'w') as f:
                    f.write(f"Image: {image_path}\n")
                    f.write(f"Number of keypoints: {len(keypoints)}\n")
                    f.write("Keypoints (x, y):\n")
                    for point in keypoints:
                        f.write(f"{point.pt[0]}, {point.pt[1]}\n")
                    f.write("Descriptors:\n")
                    for descriptor in descriptors:
                        f.write(" ".join(map(str, descriptor)) + "\n")
                print(f"Đặc trưng đã lưu vào file: {text_file_path}")

if __name__ == "__main__":
    fr = FaceRecognition()
    fr.select_folder_and_process_images()
