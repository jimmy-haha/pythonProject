import sys

from PyQt6.QtWidgets import QApplication, QVBoxLayout, QLabel, QLineEdit, QPushButton, QWidget


class BMICalculator(QWidget):
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("BMI Calculator")
        
        self.layout = QVBoxLayout()
        self.label1 = QLabel("Weight (kg):")
        self.input_weight = QLineEdit()
        self.input_weight.setPlaceholderText("Enter weight in kg")
        
        self.label2 = QLabel("Height (cm):")
        self.input_height = QLineEdit()
        self.input_height.setPlaceholderText("Enter height in cm")
        
        self.button = QPushButton("Calculate MBI")
        self.calculated_result = QLabel("")
        
        self.layout.addWidget(self.label1)
        self.layout.addWidget(self.input_weight)
        self.layout.addWidget(self.label2)
        self.layout.addWidget(self.input_height)
        self.layout.addWidget(self.button)
        self.layout.addWidget(self.calculated_result)
        
        self.setLayout(self.layout)
        self.button.clicked.connect(self.convert)
    
    def convert(self):
        try:
            weight = float(self.input_weight.text())
            height = float(self.input_height.text())
            
            self.calculated_result.setText(f"你的BMI是: {weight / (height ** 2)}")
        except ValueError:
            self.calculated_result.setText("请输入数字!")


app = QApplication(sys.argv)
window = BMICalculator()
window.show()
sys.exit(app.exec())
