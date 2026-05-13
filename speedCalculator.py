from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QLabel, QComboBox, QPushButton, QGridLayout
import sys


class SpeedCalculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Speed calculator")
        grid = QGridLayout()

        # Distance Widget
        Distance_label = QLabel("Distance: ")
        self.Distance_lineEdit = QLineEdit()

        # Time hours
        Time_label = QLabel("Time: ")
        self.Time_lineEdit = QLineEdit()

        # calculate Button
        Calculate_button = QPushButton("Calculate")
        Calculate_button.clicked.connect(self.speed_calc)
        # OutputLabel
        self.Output_label = QLabel("")

        self.combo = QComboBox()
        self.combo.addItems(['metric', 'imperial'])


        grid.addWidget(Distance_label, 0, 0)
        grid.addWidget(self.Distance_lineEdit, 0, 1)

        grid.addWidget(Time_label, 1, 0)
        grid.addWidget(self.Time_lineEdit, 1 ,1)

        grid.addWidget(Calculate_button, 2, 1, 1, 2)

        grid.addWidget(self.Output_label, 3, 0)

        grid.addWidget(self.combo, 0, 3)

        self.setLayout(grid)

    def speed_calc(self):

        distance = float(self.Distance_lineEdit.text())
        time = float(self.Time_lineEdit.text())

        speed = distance/time

        if self.combo.currentText() == 'metric':
            speed = round(speed, 2)
            unit = 'km/h'

        if self.combo.currentText() == 'imperial':
            speed = round(speed * 0.609, 2)
            unit = 'mph'

        self.Output_label.setText(f"speed is {speed} {unit}")



app = QApplication(sys.argv)
age_calculator = SpeedCalculator()
age_calculator.show()
sys.exit(app.exec())

