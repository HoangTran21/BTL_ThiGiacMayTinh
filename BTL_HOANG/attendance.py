from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Attendance(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 750)
        self.central_widget = QtWidgets.QWidget(MainWindow)
        self.central_widget.setObjectName("central_widget")

        self.title_label = QtWidgets.QLabel(self.central_widget)
        self.title_label.setGeometry(QtCore.QRect(160, 10, 481, 71))
        font = QtGui.QFont()
        font.setPointSize(20)
        self.title_label.setFont(font)
        self.title_label.setObjectName("title_label")

        self.recognition_group = QtWidgets.QGroupBox(self.central_widget)
        self.recognition_group.setGeometry(QtCore.QRect(20, 110, 441, 561))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.recognition_group.setFont(font)
        self.recognition_group.setObjectName("recognition_group")

        self.recognition_type_label = QtWidgets.QLabel(self.recognition_group)
        self.recognition_type_label.setGeometry(QtCore.QRect(70, 70, 131, 21))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.recognition_type_label.setFont(font)
        self.recognition_type_label.setObjectName("recognition_type_label")

        self.recognition_type_combo = QtWidgets.QComboBox(self.recognition_group)
        self.recognition_type_combo.setGeometry(QtCore.QRect(210, 70, 131, 21))
        font = QtGui.QFont()
        font.setPointSize(8)
        self.recognition_type_combo.setFont(font)
        self.recognition_type_combo.setObjectName("recognition_type_combo")
        self.recognition_type_combo.addItem("Check In")
        self.recognition_type_combo.addItem("Check Out")

        self.open_camera_button = QtWidgets.QPushButton(self.recognition_group)
        self.open_camera_button.setGeometry(QtCore.QRect(60, 480, 161, 41))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.open_camera_button.setFont(font)
        self.open_camera_button.setObjectName("open_camera_button")

        self.close_camera_button = QtWidgets.QPushButton(self.recognition_group)
        self.close_camera_button.setGeometry(QtCore.QRect(230, 480, 161, 41))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.close_camera_button.setFont(font)
        self.close_camera_button.setObjectName("close_camera_button")

        self.image_preview_label = QtWidgets.QLabel(self.recognition_group)
        self.image_preview_label.setGeometry(QtCore.QRect(60, 120, 350, 350))
        self.image_preview_label.setFrameShape(QtWidgets.QFrame.Box)
        self.image_preview_label.setFrameShadow(QtWidgets.QFrame.Plain)
        self.image_preview_label.setScaledContents(True)
        self.image_preview_label.setObjectName("image_preview_label")

        self.success_group = QtWidgets.QGroupBox(self.central_widget)
        self.success_group.setGeometry(QtCore.QRect(480, 120, 281, 391))
        self.success_group.setObjectName("success_group")

        self.student_id_label = QtWidgets.QLabel(self.success_group)
        self.student_id_label.setGeometry(QtCore.QRect(30, 230, 120, 16))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.student_id_label.setFont(font)
        self.student_id_label.setObjectName("student_id_label")

        self.student_name_label = QtWidgets.QLabel(self.success_group)
        self.student_name_label.setGeometry(QtCore.QRect(30, 290, 120, 16))
        font = QtGui.QFont()
        font.setPointSize(9)
        self.student_name_label.setFont(font)
        self.student_name_label.setObjectName("student_name_label")

        self.student_image_label = QtWidgets.QLabel(self.success_group)
        self.student_image_label.setGeometry(QtCore.QRect(70, 50, 160, 160))
        self.student_image_label.setFrameShape(QtWidgets.QFrame.Box)
        self.student_image_label.setFrameShadow(QtWidgets.QFrame.Plain)
        self.student_image_label.setScaledContents(True)
        self.student_image_label.setObjectName("student_image_label")

        self.student_id_input = QtWidgets.QPlainTextEdit(self.success_group)
        self.student_id_input.setGeometry(QtCore.QRect(130, 220, 130, 31))
        self.student_id_input.setObjectName("student_id_input")

        self.student_name_input = QtWidgets.QPlainTextEdit(self.success_group)
        self.student_name_input.setGeometry(QtCore.QRect(130, 280, 130, 31))
        self.student_name_input.setObjectName("student_name_input")
        
        # Add the "Lưu thông tin sinh viên đã điểm danh" button and position it below the name_text_edit
        self.save_attendance_button = QtWidgets.QPushButton(self.success_group)
        self.save_attendance_button.setGeometry(
            QtCore.QRect(
                (self.success_group.width() - 180) // 2,  # Center horizontally
                self.student_name_input.geometry().bottom() + 20,  # Position 20px below the name_text_edit
                180,  # Button width
                40    # Button height
            )
        )
        self.save_attendance_button.setObjectName("save_attendance_button")




        MainWindow.setCentralWidget(self.central_widget)
        self.menu_bar = QtWidgets.QMenuBar(MainWindow)
        self.menu_bar.setGeometry(QtCore.QRect(0, 0, 800, 26))
        self.menu_bar.setObjectName("menu_bar")
        MainWindow.setMenuBar(self.menu_bar)

        self.status_bar = QtWidgets.QStatusBar(MainWindow)
        self.status_bar.setObjectName("status_bar")
        MainWindow.setStatusBar(self.status_bar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Hệ thống điểm danh khuôn mặt"))
        self.title_label.setText(_translate("MainWindow", "Hệ thống điểm danh khuôn mặt"))
        self.recognition_group.setTitle(_translate("MainWindow", "Màn hình nhận diện"))
        self.recognition_type_label.setText(_translate("MainWindow", "Loại điểm danh:"))
        self.recognition_type_combo.setItemText(0, _translate("MainWindow", "Check In"))
        self.recognition_type_combo.setItemText(1, _translate("MainWindow", "Check Out"))
        self.open_camera_button.setText(_translate("MainWindow", "Mở camera"))
        self.close_camera_button.setText(_translate("MainWindow", "Đóng camera"))
        self.success_group.setTitle(_translate("MainWindow", "Thông tin sinh viên"))
        self.student_id_label.setText(_translate("MainWindow", "Mã sinh viên:"))
        self.student_name_label.setText(_translate("MainWindow", "Tên sinh viên:"))
        self.save_attendance_button.setText(_translate("MainWindow", "Lưu thông tin điểm danh"))
