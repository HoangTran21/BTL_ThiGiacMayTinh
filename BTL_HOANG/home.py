import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton
from home_ui import Ui_MainWindow
from logic_student_management import StudentManagementLogic
from attendance_logic import Attendance_Logic
from PyQt5.QtGui import QDesktopServices
from PyQt5.QtCore import QUrl
import pandas as pd
import sqlite3
from datetime import datetime
import openpyxl

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Kết nối sự kiện
        self.ui.btnStudent.clicked.connect(self.openStudentManagement)
        self.ui.btnRecognition.clicked.connect(self.openAttendance)
        self.ui.btnStatistics.clicked.connect(self.openStatistic)
        self.ui.btnViewImages.clicked.connect(self.openViewImages)
        

    def openStatistic(self):
        conn = sqlite3.connect('face_recognition.db')
        cursor = conn.cursor()

        cursor.execute("SELECT student_id, student_name, attendance_time FROM attendance")
        attendance_data = cursor.fetchall()

        conn.close()

        # Chuyển dữ liệu thành DataFrame của pandas
        df = pd.DataFrame(attendance_data, columns=["Mã sinh viên", "Tên sinh viên", "Giờ điểm danh"])

        df["Giờ điểm danh"] = pd.to_datetime(df["Giờ điểm danh"]).dt.tz_localize('UTC').dt.tz_convert('Asia/Ho_Chi_Minh').dt.tz_localize(None)
            
        today = datetime.now()
        date_str = today.strftime("%d_%m_%Y")  # Định dạng ngày_tháng_năm

        file_path = f"BTL_HOANG/assets/Excels/diem_danh_{date_str}.xlsx"

        df.to_excel(file_path, index=False)
        
        workbook = openpyxl.load_workbook(file_path)
        worksheet = workbook.active
        
        column_widths = {
            'A': 15,
            'B': 25,
            'C': 30
        }
        
        for column, width in column_widths.items():
            worksheet.column_dimensions[column].width = width
            
        workbook.save(file_path)

        QDesktopServices.openUrl(QUrl.fromLocalFile(file_path))

    
    def openViewImages(self):
        folder_path = r"BTL_HOANG\assets\Photos"
        QDesktopServices.openUrl(QUrl.fromLocalFile(folder_path))

    def openStudentManagement(self):
        self.studentWindow = StudentManagementLogic()
        self.studentWindow.show()
        
        self.studentWindow.closeEvent = self.showMainWindow

        self.hide()
    def openAttendance(self):
        self.attendanceWindow = Attendance_Logic()
        self.attendanceWindow.show()
        
        self.attendanceWindow.closeEvent = self.showMainWindow

        self.hide()

    def showMainWindow(self, event):
        self.show()
        event.accept()

def main():
    app = QApplication(sys.argv)
    mainWindow = MainWindow()
    mainWindow.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()