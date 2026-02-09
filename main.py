from PyQt6.QtWidgets import QWidget, QPushButton, QLabel, QMainWindow, QApplication
from PyQt6.QtGui import QAction
import sys


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student management system")

        # Menu bars

        file_menu_bar = self.menuBar().addMenu("&File")
        help_menu_bar = self.menuBar().addMenu("&Help")

        add_student_action = QAction("Add Student", self)
        file_menu_bar.addAction(add_student_action)

        about_action = QAction("help", self)
        help_menu_bar.addAction(about_action)


app = QApplication(sys.argv)
mainwindow = MainWindow()
mainwindow.show()
sys.exit(app.exec())
