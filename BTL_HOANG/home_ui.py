# -*- coding: utf-8 -*-
# File: home_ui.py

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(530, 526)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Button: Quản lý sinh viên
        self.btnStudent = QtWidgets.QPushButton(self.centralwidget)
        self.btnStudent.setGeometry(QtCore.QRect(80, 110, 141, 121))
        self.btnStudent.setIcon(QtGui.QIcon("./BTL_HOANG/assets/images/student.jpg"))
        self.btnStudent.setIconSize(QtCore.QSize(80, 80))
        self.btnStudent.setObjectName("btnStudent")
        
        # Label: Quản lý sinh viên
        self.lblStudent = QtWidgets.QLabel(self.centralwidget)
        self.lblStudent.setGeometry(QtCore.QRect(100, 230, 91, 31))
        self.lblStudent.setFont(QtGui.QFont("", 12))
        self.lblStudent.setAlignment(QtCore.Qt.AlignCenter)
        self.lblStudent.setText("Sinh viên")
        
        # Button: Điểm danh
        self.btnRecognition = QtWidgets.QPushButton(self.centralwidget)
        self.btnRecognition.setGeometry(QtCore.QRect(310, 110, 141, 121))
        self.btnRecognition.setIcon(QtGui.QIcon("./BTL_HOANG/assets/images/diemdanh.jpg"))
        self.btnRecognition.setIconSize(QtCore.QSize(80, 80))
        self.btnRecognition.setObjectName("btnRecognition")
        
        # Label: Điểm danh
        self.lblRecognition = QtWidgets.QLabel(self.centralwidget)
        self.lblRecognition.setGeometry(QtCore.QRect(330, 230, 101, 31))
        self.lblRecognition.setFont(QtGui.QFont("", 12))
        self.lblRecognition.setAlignment(QtCore.Qt.AlignCenter)
        self.lblRecognition.setText("Điểm danh")
        
        # Button: Xem ảnh
        self.btnViewImages = QtWidgets.QPushButton(self.centralwidget)
        self.btnViewImages.setGeometry(QtCore.QRect(310, 290, 141, 121))
        self.btnViewImages.setIcon(QtGui.QIcon("./BTL_HOANG/assets/images/image.jpg"))
        self.btnViewImages.setIconSize(QtCore.QSize(90, 90))
        self.btnViewImages.setObjectName("btnViewImages")
        
        # Label: Xem ảnh
        self.lblViewImages = QtWidgets.QLabel(self.centralwidget)
        self.lblViewImages.setGeometry(QtCore.QRect(330, 410, 101, 31))
        self.lblViewImages.setFont(QtGui.QFont("", 12))
        self.lblViewImages.setAlignment(QtCore.Qt.AlignCenter)
        self.lblViewImages.setText("Xem ảnh")
        
        # Button: Thống kê
        self.btnStatistics = QtWidgets.QPushButton(self.centralwidget)
        self.btnStatistics.setGeometry(QtCore.QRect(80, 290, 141, 121))
        self.btnStatistics.setIcon(QtGui.QIcon("./BTL_HOANG/assets/images/thongke.jpg"))
        self.btnStatistics.setIconSize(QtCore.QSize(80, 80))
        self.btnStatistics.setObjectName("btnStatistics")
        
        # Label: Thống kê
        self.lblStatistics = QtWidgets.QLabel(self.centralwidget)
        self.lblStatistics.setGeometry(QtCore.QRect(100, 410, 91, 31))
        self.lblStatistics.setFont(QtGui.QFont("", 12))
        self.lblStatistics.setAlignment(QtCore.Qt.AlignCenter)
        self.lblStatistics.setText("Thống kê")
        
        # Tiêu đề chính
        self.lblTitle = QtWidgets.QLabel(self.centralwidget)
        self.lblTitle.setGeometry(QtCore.QRect(70, 30, 401, 31))
        self.lblTitle.setFont(QtGui.QFont("", 14))
        self.lblTitle.setText("Ứng dụng điểm danh bằng khuôn mặt")
        
        MainWindow.setCentralWidget(self.centralwidget)
        MainWindow.setWindowTitle("Ứng dụng điểm danh")
