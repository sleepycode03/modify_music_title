# -*- coding: utf-8 -*-
__author__  = 'kimtfl03@naver.com'

import sys
from time import sleep
import os
from PyQt5 import QtCore, QtGui, QtWidgets
import eyed3
import time

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        self.is_start_connect = False
        self.old_file_list = None

        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 650)
        MainWindow.setWindowTitle(_translate("MainWindow", "음악 제목 변경 프로그램 ver:1.0.0"))
        MainWindow.setMaximumSize(800,650)
        MainWindow.setStyleSheet("""
            QMainWindow, QWidget#centralwidget {
                background-color: #f6f8fa;
                font-family: "Malgun Gothic", "맑은 고딕", sans-serif;
            }
            QGroupBox {
                background-color: #ffffff;
                border: 1px solid #d8dee4;
                border-radius: 8px;
                margin-top: 8px;
                font-weight: bold;
                color: #334155;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 14px;
                padding: 0 6px;
            }
            QRadioButton {
                color: #1e293b;
                font-size: 9.5pt;
            }
            QLineEdit {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 0 8px;
            }
            QPushButton {
                background-color: #ffffff;
                color: #1e293b;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                font-size: 9.5pt;
            }
            QPushButton:hover {
                background-color: #f1f5f9;
            }
            QTreeWidget {
                background-color: #ffffff;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
            }
            QHeaderView::section {
                background-color: #f1f5f9;
                color: #334155;
                border: none;
                border-bottom: 1px solid #d8dee4;
                padding: 5px 8px;
                font-weight: bold;
            }
        """)

        self.filter_mode = "mode1"

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        self.ModegroupBox = QtWidgets.QGroupBox("모드 선택", self.centralwidget)
        self.ModegroupBox.move(50, 18)
        self.ModegroupBox.resize(700, 82)

        self.radio1 = QtWidgets.QRadioButton("'-'앞뒤로 공백 생성", self.centralwidget)
        self.radio1.move(64, 55)
        self.radio1.clicked.connect(self.mode_select_radioBton_clicked)
        self.radio1.setChecked(True)
    
        self.radio2 = QtWidgets.QRadioButton("제목 앞부분 자르기", self.centralwidget)
        self.radio2.move(212, 55)
        self.radio2.clicked.connect(self.mode_select_radioBton_clicked)
    
        self.radio3 = QtWidgets.QRadioButton("아티스트·제목 순서 변경", self.centralwidget)
        self.radio3.clicked.connect(self.mode_select_radioBton_clicked)
        self.radio3.move(362, 55)

        self.radio4 = QtWidgets.QRadioButton("아티스트·제목으로 생성", self.centralwidget)
        self.radio4.clicked.connect(self.mode_select_radioBton_clicked)
        self.radio4.move(546, 55)

        self.IOgroupBox = QtWidgets.QGroupBox("입력 and 출력", self.centralwidget)
        self.IOgroupBox.move(50, 118)
        self.IOgroupBox.resize(700, 250)

        self.state_label_title = QtWidgets.QLabel(self.centralwidget)
        self.state_label_title.setGeometry(QtCore.QRect(320, 136, 160, 36))
        font = QtGui.QFont()
        font.setPointSize(13)
        font.setBold(True)
        self.state_label_title.setFont(font)
        self.state_label_title.setAlignment(QtCore.Qt.AlignCenter)
        self.state_label_title.setObjectName("state_label")
        self.state_label_title.setText(_translate("MainWindow", "< 출 력 >"))

        self.state_label = QtWidgets.QLabel(self.centralwidget)
        self.state_label.setGeometry(QtCore.QRect(70, 180, 660, 84))
        font = QtGui.QFont()
        font.setPointSize(10)
        self.state_label.setFont(font)
        self.state_label.setObjectName("state_label")
        self.state_label.setText(_translate("MainWindow", "'-'가 두개가 있으면 오류가 발생할수도 있습니다.\n입력 없이 시작버튼을 누르면 시작합니다."))
        self.state_label.setTextInteractionFlags(QtCore.Qt.TextSelectableByMouse)
        self.state_label.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.state_label.setStyleSheet("background-color: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 8px; color: #334155;")

        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(70, 282, 570, 32))
        self.lineEdit.setObjectName("lineEdit")

        self.error_label = QtWidgets.QLabel(self.centralwidget)
        self.error_label.setGeometry(QtCore.QRect(70, 322, 265, 31))
        font = QtGui.QFont()
        font.setPointSize(11)
        self.error_label.setFont(font)
        self.error_label.setObjectName("error_label")
        self.error_label.setText(_translate("MainWindow", "※파일을 먼저 추가해주세요※"))
        self.error_label.hide()

        self.connect_btn = QtWidgets.QPushButton(self.centralwidget)
        self.connect_btn.setGeometry(QtCore.QRect(652, 282, 78, 32))
        font = QtGui.QFont()
        font.setPointSize(11)
        font.setBold(True)
        self.connect_btn.setFont(font)
        self.connect_btn.setStyleSheet("background-color: #2563eb; color: #ffffff; border: 1px solid #1d4ed8; border-radius: 6px;")
        self.connect_btn.setObjectName("connect_btn")
        self.connect_btn.setText(_translate("MainWindow", "시 작"))
        self.connect_btn.clicked.connect(self.start_clicked)

        self.FolderGroupBox = QtWidgets.QGroupBox("파일 목록", self.centralwidget)
        self.FolderGroupBox.move(50, 392)
        self.FolderGroupBox.resize(700, 234)

        self.get_folder_btn = QtWidgets.QPushButton(self.centralwidget)
        self.get_folder_btn.setGeometry(QtCore.QRect(66, 420, 82, 30))
        self.get_folder_btn.setObjectName("get_folder_btn")
        self.get_folder_btn.setText(_translate("MainWindow", "폴더 추가"))
        self.get_folder_btn.clicked.connect(self.folder_add_clicked)

        self.apply_btn = QtWidgets.QPushButton(self.centralwidget)
        self.apply_btn.setGeometry(QtCore.QRect(156, 420, 82, 30))
        self.apply_btn.setObjectName("apply_btn")
        self.apply_btn.setText(_translate("MainWindow", "적용하기"))
        self.apply_btn.clicked.connect(self.apply_btn_clicked)

        self.file_loading_state_label = QtWidgets.QLabel(self.centralwidget)
        self.file_loading_state_label.setGeometry(QtCore.QRect(150, 420, 65, 31))
        font = QtGui.QFont()
        font.setPointSize(13)
        self.file_loading_state_label.setFont(font)
        self.file_loading_state_label.setObjectName("file_loading_state_label")
        self.file_loading_state_label.setText(_translate("MainWindow", "로딩중..."))
        self.file_loading_state_label.hide()

        #file list-----------------------------------------------------------------------------

        self.file_list_widget = QtWidgets.QTreeWidget(self.centralwidget)
        self.file_list_widget.setColumnCount(3)
        self.file_list_widget.setHeaderLabels(["이름", "제목", "아티스트"])
        self.file_list_widget.setGeometry(QtCore.QRect(60, 460, 680, 155))
        self.file_list_item_obj = self.file_list_widget.invisibleRootItem()
        self.file_list_widget.setColumnWidth(0,350)
        self.file_list_widget.setColumnWidth(1,175)
        self.file_list_widget.setColumnWidth(2,175)
        
        #----------------------------------------------------------------------------------------

        # self.label5 = QtWidgets.QLabel(self.centralwidget)
        # self.label5.setGeometry(QtCore.QRect(680, 120, 231, 251))
        # font = QtGui.QFont()
        # font.setPointSize(13)
        # self.label5.setFont(font)
        # self.label5.setStyleSheet("background-color:white")
        # self.label5.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        # self.label5.setObjectName("label5")
        # self.label5.setWordWrap(True)
        # self.label5.setTextInteractionFlags(QtCore.Qt.TextSelectableByMouse)
        
        # self.get_url = QtWidgets.QLineEdit(self.centralwidget)
        # self.get_url.setGeometry(QtCore.QRect(130, 460, 661, 31))
        # self.get_url.setObjectName("get_url")


        # self.label6 = QtWidgets.QLabel(self.centralwidget)
        # self.label6.setGeometry(QtCore.QRect(60, 460, 71, 31))
        # font = QtGui.QFont()
        MainWindow.setCentralWidget(self.centralwidget)

        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1000, 21))
        self.menubar.setObjectName("menubar")
        self.MenuBar = QtWidgets.QMenu(self.menubar)
        self.MenuBar.setObjectName("MenuBar")
        self.MenuBar.setTitle(_translate("MainWindow", "MENU"))
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
#---------------------------------------------------------------------------------------------------------------------------

    def mode_select_radioBton_clicked(self):
        print("hello")
        if self.radio1.isChecked():
            print("Radio 1")
            self.filter_mode = "mode1"
            self.state_label.setText("'-'가 두개가 있으면 오류가 발생할수도 있습니다.\n입력 없이 시작버튼을 누르면 시작합니다.")

        elif self.radio2.isChecked():
            self.filter_mode = "mode2"
            self.state_label.setText('자르고 싶은만큼의 글자 수를 입력해주세요.(빈공간도 포함합니다.)\n예-->이름: "001. SG워너비 - 내사람"  / 앞에 있는 숫자와 빈공간을 지우려한다.\n입력:5,  결과-->"SG워너비 - 내사람"')

        elif self.radio3.isChecked():
            self.filter_mode = "mode3"
            self.state_label.setText("폴더 내에 있는 파일 전체의 아티스트와 제목의 위치를 변경합니다.\n'-'를 기준으로 나누기 때문에 없거나 두개 이상이 있으면 에러가 날수도 있습니다.\n'-'앞뒤에 여백이 있어야 제대로 작동됩니다. 만약 여백이 없다면 1번 기능을 사용하여 먼저 여백을 만들어주세요.\n↓확장자의 글자수를 입력해주세요. (.도 포함)↓")

        elif self.radio4.isChecked():
            self.filter_mode = "mode4"  
            self.state_label.setText("음악 파일 속에 있는 아티스트와 제목 메타 데이터를 이용해서 제목을 생성합니다.\n예--> '아티스트: SG워너비', '제목: 내사람'\n결과 => 'SG워너비 - 내사람'")  

    def folder_add_clicked(self):
        self.select_folder = QtWidgets.QFileDialog.getExistingDirectory(self.centralwidget, "폴더 선택", os.getenv("HOME")) 
        try:
            self.old_file_list = os.listdir(self.select_folder) 
            self.new_file_list = []
            self.file_list_widget.clear()
                    
            for i in range(len(self.old_file_list)):
                self.music_file = self.select_folder + '/' + self.old_file_list[i]
                Mtag = eyed3.load(self.music_file)
                if Mtag == None or Mtag.tag == None:
                    self.new_file_list.append([self.old_file_list[i], "없음", "없음", self.old_file_list[i]])

                    self.new_item = QtWidgets.QTreeWidgetItem()
                    self.new_item.setText(0, self.old_file_list[i])
                    self.new_item.setText(1, "없음")
                    self.new_item.setText(2, "없음")

                    self.file_list_item_obj.addChild(self.new_item)
                else:
                    self.new_file_list.append([self.old_file_list[i], Mtag.tag.title, Mtag.tag.artist, self.old_file_list[i]])

                    self.new_item = QtWidgets.QTreeWidgetItem()
                    self.new_item.setText(0, self.old_file_list[i])
                    self.new_item.setText(1, Mtag.tag.title)
                    self.new_item.setText(2, Mtag.tag.artist)

                    self.file_list_item_obj.addChild(self.new_item)
        
        except Exception as e:
            pass

#filter start------------------------------------------------------------------------------------------------------------------------------------------

    def start_clicked(self):

        if self.old_file_list:
            self.error_label.hide()

            if self.radio1.isChecked():
                self.file_list_widget.clear()

                for i in range(len(self.new_file_list)):
                    for j in range(len(self.new_file_list[i][3])):
                        if self.new_file_list[i][3][j] == '-':
                            k = self.new_file_list[i][3][:j] + ' ' + self.new_file_list[i][3][j] + ' ' + self.new_file_list[i][3][j + 1:] 
                            self.new_file_list[i][3] = k
                            break   

                for i in range(len(self.old_file_list)):
                    self.new_item = QtWidgets.QTreeWidgetItem()
                    self.new_item.setText(0, self.new_file_list[i][3])
                    self.new_item.setText(1, self.new_file_list[i][1])
                    self.new_item.setText(2, self.new_file_list[i][2])

                    self.file_list_item_obj.addChild(self.new_item)
                
            elif self.radio2.isChecked():
                get_Index = int(self.lineEdit.text())
                for i2 in range(len(self.new_file_list)):
                    self.new_file_list[i2][3] = self.new_file_list[i2][3][get_Index:]
                self.lineEdit.clear()

                self.file_list_widget.clear()

                for i in range(len(self.old_file_list)):
                    self.new_item = QtWidgets.QTreeWidgetItem()
                    self.new_item.setText(0, self.new_file_list[i][3])
                    self.new_item.setText(1, self.new_file_list[i][1])
                    self.new_item.setText(2, self.new_file_list[i][2])

                    self.file_list_item_obj.addChild(self.new_item)

            elif self.radio3.isChecked():
                Format_count = int(self.lineEdit.text())

                for i in range(len(self.new_file_list)):
                    for count in range(len(self.new_file_list[i][3])):
                        if self.new_file_list[i][3][count] == '-':
                            modifyWord = self.new_file_list[i][3][count + 2:len(self.new_file_list[i][3]) - Format_count] + ' ' + self.new_file_list[i][3][count] + ' ' + self.new_file_list[i][3][:count - 1] + self.new_file_list[i][3][len(self.new_file_list[i][3]) - Format_count:]
                            self.new_file_list[i][3] = modifyWord
                            break

                self.lineEdit.clear()
                self.file_list_widget.clear()

                for i in range(len(self.old_file_list)):
                    self.new_item = QtWidgets.QTreeWidgetItem()
                    self.new_item.setText(0, self.new_file_list[i][3])
                    self.new_item.setText(1, self.new_file_list[i][1])
                    self.new_item.setText(2, self.new_file_list[i][2])

                    self.file_list_item_obj.addChild(self.new_item)

            elif self.radio4.isChecked():
                for i in range(len(self.new_file_list)):
                    if self.new_file_list[i][2] == None or self.new_file_list[i][1] == None:
                        pass
                    else:
                        self.new_file_list[i][3] = self.new_file_list[i][2] + ' - ' + self.new_file_list[i][1] + ".mp3"

                self.file_list_widget.clear()

                for i in range(len(self.old_file_list)):
                    self.new_item = QtWidgets.QTreeWidgetItem()
                    self.new_item.setText(0, self.new_file_list[i][3])
                    self.new_item.setText(1, self.new_file_list[i][1])
                    self.new_item.setText(2, self.new_file_list[i][2])

                    self.file_list_item_obj.addChild(self.new_item)

        else:
            self.error_label.show()

#------------------------------------------------------------------------------------------------------------------------------------------------------


    def apply_btn_clicked(self):
        for i in self.new_file_list:
            os.rename(self.select_folder + '/' + i[0], self.select_folder + '/' + i[3])
             

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
