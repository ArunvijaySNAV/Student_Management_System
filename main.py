from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QPushButton, QLabel, QLineEdit,
                             QMainWindow, QApplication, QTableWidget,
                             QTableWidgetItem, QDialog, QVBoxLayout,
                             QComboBox, QToolBar)
from PyQt6.QtGui import QAction, QIcon
import sqlite3
import sys


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student management system")
        self.setMinimumSize(800, 600)

        # Menu bars

        file_menu_bar = self.menuBar().addMenu("&File")
        help_menu_bar = self.menuBar().addMenu("&Help")
        edit_menu_bar = self.menuBar().addMenu("&Edit")

        add_student_action = QAction(QIcon('icons/icons/add.png'), "Add Student", self)
        add_student_action.triggered.connect(self.insert)
        file_menu_bar.addAction(add_student_action)

        about_action = QAction("About", self)
        help_menu_bar.addAction(about_action)

        search_action = QAction(QIcon('icons/icons/search.png'), "Search", self)
        search_action.triggered.connect(self.search)
        edit_menu_bar.addAction(search_action)

        self.table = QTableWidget()

        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id", "Name", "Course", "Mobile"))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

        # create a Tool bar and add widget
        toolbar = QToolBar()
        toolbar.setMovable(True)
        self.addToolBar(toolbar)
        toolbar.addAction(add_student_action)
        toolbar.addAction(search_action)




    def load_data(self):
        connection = sqlite3.connect("E:\StudentManagementSystem\database_SMS.db")
        result = connection.execute("SELECT * FROM students")
        self.table.setRowCount(0)

        for row_number, row_data in enumerate(result):
            self.table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.table.setItem(row_number, column_number, QTableWidgetItem(str(data)))
        connection.close()

    def insert(self):
        dialog = InsertDialog()
        dialog.exec()

    def search(self):
        dialog = SearchDialog()
        dialog.exec()


class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Insert student Data")
        self.setFixedWidth(300)
        self.setFixedHeight(150)

        layout = QVBoxLayout()


        # name holder
        self.name_line_edit = QLineEdit()
        self.name_line_edit.setPlaceholderText("Enter your name")

        # combo box courses
        self.course_combo_box = QComboBox()
        courses = ["Biology", "Math", "Astronomy", "Physics"]
        self.course_combo_box.addItems(courses)
        self.course_combo_box.setPlaceholderText("--Select--")

        # phone number holder
        self.phone_number_lineEdit = QLineEdit()
        self.phone_number_lineEdit.setPlaceholderText("Phone number")

        # submit button
        submit_button = QPushButton("Submit")
        submit_button.clicked.connect(self.add_student)

        # layout configuration
        layout.addWidget(self.name_line_edit)
        layout.addWidget(self.course_combo_box)
        layout.addWidget(self.phone_number_lineEdit)
        layout.addWidget(submit_button)

        self.setLayout(layout)

    def add_student(self):
        name = self.name_line_edit.text()
        course = self.course_combo_box.itemText(self.course_combo_box.currentIndex())
        mobile = self.phone_number_lineEdit.text()

        connection = sqlite3.connect("E:\StudentManagementSystem\database_SMS.db")
        cursor = connection.cursor()
        cursor.execute("INSERT INTO students(name, course, mobile) VALUES (?, ?, ?)",
                       (name, course, mobile))

        connection.commit()
        cursor.close()
        connection.close()
        main_window.load_data()


class SearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search student")
        self.setFixedWidth(300)
        self.setFixedWidth(300)

        layout = QVBoxLayout()

        self.search_name = QLineEdit()
        self.search_name.setPlaceholderText("Search name")
        search_button = QPushButton('search')
        search_button.clicked.connect(self.search)

        layout.addWidget(self.search_name)
        layout.addWidget(search_button)

        self.setLayout(layout)

    def search(self):
        name = self.search_name.text()
        connection = sqlite3.connect("E:\StudentManagementSystem\database_SMS.db")
        cursor = connection.cursor()

        result = cursor.execute("SELECT * FROM students WHERE name=?", (name,))
        rows = list(result)
        print(rows)

        items = main_window.table.findItems(name, Qt.MatchFlag.MatchFixedString)
        for item in items:
            print(item)
            main_window.table.item(item.row(), 1).setSelected(True)

        cursor.close()
        connection.close()


app = QApplication(sys.argv)
main_window = MainWindow()
main_window.show()
main_window.load_data()
sys.exit(app.exec())
