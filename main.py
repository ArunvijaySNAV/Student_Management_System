from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QWidget, QPushButton, QLabel, QLineEdit,
                             QMainWindow, QApplication, QTableWidget,
                             QTableWidgetItem, QDialog, QVBoxLayout,
                             QComboBox, QToolBar, QStatusBar, QGridLayout,
                             QMessageBox)
from PyQt6.QtGui import QAction, QIcon
import mysql.connector
import sqlite3
import sys


class ConnectionDataBase:
    def __init__(self, host='localhost', user='root', password='281025', database='school'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def connect(self):
        connection = mysql.connector.connect(host=self.host, user=self.user,
                                             password=self.password, database=self.database)
        return connection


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
        about_action.triggered.connect(AboutDialog)
        help_menu_bar.addAction(about_action)

        search_action = QAction(QIcon('icons/icons/search.png'), "Search", self)
        search_action.triggered.connect(self.search)
        edit_menu_bar.addAction(search_action)

        self.table = QTableWidget()

        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("Id", "Name", "Course", "Mobile"))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

        # create a Tool bar and add widget.
        toolbar = QToolBar()
        toolbar.setMovable(True)
        self.addToolBar(toolbar)
        toolbar.addAction(add_student_action)
        toolbar.addAction(search_action)

        # create a Status bar and add widget.
        self.statusbar = QStatusBar()
        self.setStatusBar(self.statusbar)

        # detect a cell click
        self.table.cellClicked.connect(self.cell_clicked)

    def cell_clicked(self):
        edit_button = QPushButton('Edit Record')
        edit_button.clicked.connect(self.edit)

        delete_button = QPushButton('Delete Record')
        delete_button.clicked.connect(self.delete)

        '''Not to repeat the edit button and the delete button'''
        # To instantiate a children variable from .findChildren

        children = self.findChildren(QPushButton)
        if children:
            for child in children:
                self.statusbar.removeWidget(child)

        self.statusbar.addWidget(edit_button)
        self.statusbar.addWidget(delete_button)

    def load_data(self):
        connection = ConnectionDataBase().connect()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students")
        result = cursor.fetchall()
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

    def edit(self):
        dialog = EditDialog()
        dialog.exec()

    def delete(self):
        dialog = DeleteDialog()
        dialog.exec()


class AboutDialog(QMessageBox):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('About')
        content = f"Refer Documentary"
        self.setText(content)


class EditDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Update student Data")
        self.setFixedWidth(300)
        self.setFixedHeight(150)

        layout = QVBoxLayout()

        # Accessing to the present values in the system.
        # Get student from the selected row.
        index = main_window.table.currentRow()

        self.student_id = main_window.table.item(index, 0).text()
        student_name = main_window.table.item(index, 1).text()
        student_course = main_window.table.item(index, 2).text()
        student_mobile = main_window.table.item(index, 3).text()

        # name holder
        self.name_line_edit = QLineEdit(student_name)
        self.name_line_edit.setPlaceholderText("Enter your name")

        # combo box courses
        self.course_combo_box = QComboBox()
        courses = ["Biology", "Math", "Astronomy", "Physics"]
        self.course_combo_box.addItems(courses)
        self.course_combo_box.setCurrentText(student_course)

        # phone number holder
        self.phone_number_lineEdit = QLineEdit(student_mobile)
        self.phone_number_lineEdit.setPlaceholderText('mobile')

        # submit button
        submit_button = QPushButton("Update")
        submit_button.clicked.connect(self.update_student)

        # layout configuration
        layout.addWidget(self.name_line_edit)
        layout.addWidget(self.course_combo_box)
        layout.addWidget(self.phone_number_lineEdit)
        layout.addWidget(submit_button)

        self.setLayout(layout)

    def update_student(self):
        connection = ConnectionDataBase().connect()
        cursor = connection.cursor()
        cursor.execute('UPDATE students SET name = %s, course = %s, mobile = %s where id = %s',
                       (self.name_line_edit.text(),
                                  self.course_combo_box.itemText(self.course_combo_box.currentIndex()),
                                  self.phone_number_lineEdit.text(),
                                  self.student_id))
        connection.commit()
        cursor.close()
        connection.close()
        main_window.load_data()


class DeleteDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Delete student Data")

        layout = QGridLayout()

        label = QLabel("Are you sure want to delete the record?")
        self.yes_button = QPushButton('yes')
        self.no_button = QPushButton('no')

        self.yes_button.clicked.connect(self.update_student)

        layout.addWidget(label, 0, 0, 1, 2)
        layout.addWidget(self.yes_button, 1, 0)
        layout.addWidget(self.no_button, 1, 1)

        self.setLayout(layout)


    def update_student(self):
        # Access the student id to delete.
        index = main_window.table.currentRow()
        student_id = main_window.table.item(index, 0).text()
        student_name = main_window.table.item(index, 1).text()

        connection = ConnectionDataBase().connect()
        cursor = connection.cursor()
        cursor.execute('delete from students where id = %s', (student_id, ))

        connection.commit()
        cursor.close()
        connection.close()
        main_window.load_data()

        self.close()

        message_box = QMessageBox()
        message_box.setWindowTitle("Sucessful")
        message_box.setText(f'{student_name} was successfully deleted.')
        message_box.exec()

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

        connection = ConnectionDataBase().connect()
        cursor = connection.cursor()
        cursor.execute("INSERT INTO students(name, course, mobile) VALUES (%s, %s, %s)",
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
        connection = ConnectionDataBase().connect()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM students WHERE name=%s", (name,))
        result = cursor.fetchall()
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
