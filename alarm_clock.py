
#===========================================================================================#
#                                   making a alaram clock using pyqt5
#===========================================================================================#

from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel,QWidget,
                             QVBoxLayout,QPushButton,
                             QTimeEdit,QLineEdit,QMessageBox
                             )
from PyQt5.QtGui import QIcon, QFont   # Ensure you have an 'icon.png' file in the same directory use QIcon('icon.png') for image
from PyQt5.QtCore import Qt,QTime,QTimer
from pygame import mixer
import pygame
import sys

class mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.label=QLabel("set your alarm",self)
        self.timeedit=QTimeEdit(self)
        self.lineedit=QLineEdit(self)
        self.button=QPushButton("set alarm",self)
        self.timer=QTimer(self)
        self.initui()
        
    def initui(self):
        self.setGeometry(700,300,400,400)
        self.setWindowTitle("alarm clock")
        self.label.setFont(QFont("italic",16))
        self.label.setAlignment(Qt.AlignCenter)
        self.timeedit.setDisplayFormat("hh:mm:ss AP")
        self.timeedit.setFont(QFont("italic",16))
        self.lineedit.setPlaceholderText("enter alarm name")
        self.lineedit.setFont(QFont("italic",16))
        self.button.setFont(QFont("italic",16))
        self.button.clicked.connect(self.set_alarm)
        self.timer.timeout.connect(self.check_alarm)
            
        vbox=QVBoxLayout()
        vbox.addWidget(self.label)
        vbox.addWidget(self.timeedit)
        vbox.addWidget(self.lineedit)
        vbox.addWidget(self.button)
        
        central_widget=QWidget()
        central_widget.setLayout(vbox)
        self.setCentralWidget(central_widget)
        
        self.setStyleSheet("""
            QMainWindow{
                background-color: black;
            }
            QLabel{
                color: white;
                font-size: 24px;
            }
            QTimeEdit{
                color: blue;
                font-size: 20px;
            }
            QLineEdit{
                color: green;
                font-size: 20px;
            }
            QPushButton{
                background-color: white;
                font-size: 20px;
            }
            QPushButton:hover{
                background-color: grey;
            }
        
        
        """)
    def set_alarm(self):
        self.alarm_time=self.timeedit.time().toString("hh:mm:ss AP")
        self.alarm_name=self.lineedit.text()
        if not self.alarm_name:
            QMessageBox.warning(self,"Input Error","Please enter an alarm name.")
            return
        self.label.setText(f"Alarm set for {self.alarm_time} - {self.alarm_name}")
        self.timer.start(1000)
        self.button.setEnabled(False)
        self.timeedit.setEnabled(False)
        self.lineedit.setEnabled(False)

        
    def check_alarm(self):
        current_time=QTime.currentTime().toString("hh:mm:ss AP")
        if current_time==self.alarm_time:
            self.timer.stop()
            pygame.mixer.init()
            pygame.mixer.music.load("sample-3s.mp3")
            pygame.mixer.music.play(loops=-1)
            QMessageBox.information(self,"Alarm",f"Alarm: {self.alarm_name}")
            pygame.mixer.music.stop()
            self.label.setText("set your alarm")
            self.button.setEnabled(True)
            self.timeedit.setEnabled(True)
            self.lineedit.setEnabled(True)
            self.lineedit.clear()
    
    
def main():
    app=QApplication(sys.argv)
    Window=mainwindow()
    Window.show()
    sys.exit(app.exec_())
if __name__=="__main__":
    main()