from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_StudentManagementWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 500)  # Resize the main window for better balance
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Tên tiêu đề ứng dụng
        self.title_label = QtWidgets.QLabel(self.centralwidget)
        self.title_label.setGeometry(QtCore.QRect(100, 20, 400, 51))  # Adjusted size
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        font.setWeight(75)
        self.title_label.setFont(font)
        self.title_label.setAlignment(QtCore.Qt.AlignCenter)
        self.title_label.setObjectName("title_label")

        # GroupBox for student information
        self.student_group_box = QtWidgets.QGroupBox(self.centralwidget)
        self.student_group_box.setGeometry(QtCore.QRect(50, 90, 500, 365))  # Shrunk the group box
        self.student_group_box.setAlignment(QtCore.Qt.AlignCenter)
        self.student_group_box.setObjectName("student_group_box")

        # Labels and TextEdits for student details
        self.name_label = QtWidgets.QLabel(self.student_group_box)
        self.name_label.setGeometry(QtCore.QRect(20, 50, 55, 16))
        self.name_label.setObjectName("name_label")

        self.name_text_edit = QtWidgets.QTextEdit(self.student_group_box)
        self.name_text_edit.setGeometry(QtCore.QRect(90, 40, 181, 31))  # Adjusted size
        self.name_text_edit.setObjectName("name_text_edit")

        self.id_label = QtWidgets.QLabel(self.student_group_box)
        self.id_label.setGeometry(QtCore.QRect(20, 90, 81, 21))
        self.id_label.setObjectName("id_label")

        self.id_text_edit = QtWidgets.QTextEdit(self.student_group_box)
        self.id_text_edit.setGeometry(QtCore.QRect(90, 90, 181, 31))  # Adjusted size
        self.id_text_edit.setObjectName("id_text_edit")

        # Buttons for actions
        self.capture_photo_button = QtWidgets.QPushButton(self.student_group_box)
        self.capture_photo_button.setGeometry(QtCore.QRect(160, 270, 180, 40))  # Adjusted button size
        self.capture_photo_button.setObjectName("capture_photo_button")
        
        # Thêm nút "Chọn ảnh" vào GroupBox của sinh viên
        self.select_image_button = QtWidgets.QPushButton(self.student_group_box)
        self.select_image_button.setGeometry(QtCore.QRect(160, 320, 180, 40))  # Điều chỉnh vị trí và kích thước nút
        self.select_image_button.setObjectName("select_image_button")


        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Quản lý sinh viên"))
        self.title_label.setText(_translate("MainWindow", "Quản lý sinh viên"))
        self.student_group_box.setTitle(_translate("MainWindow", "Thông tin sinh viên"))
        self.name_label.setText(_translate("MainWindow", "Họ và tên:"))
        self.id_label.setText(_translate("MainWindow", "Mã sinh viên"))
        self.capture_photo_button.setText(_translate("MainWindow", "Chụp ảnh tức thời và lưu"))
        self.select_image_button.setText(_translate("MainWindow", "Chọn ảnh từ thư mục"))
