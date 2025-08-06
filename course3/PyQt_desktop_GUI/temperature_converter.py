from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget, QLineEdit, QPushButton, QLabel
import sys


class ConverterApp(QWidget):
    
    def __init__(self):
        super().__init__()
        
        self.layout = QVBoxLayout()
        self.label = QLabel("Temperature (°C)")
        self.c_input = QLineEdit('')
        self.button = QPushButton("Convert to Fahrenheit")
        self.result_label = QLabel('')
        
        self.layout.addWidget(self.label)
        self.layout.addWidget(self.c_input)
        self.layout.addWidget(self.button)
        self.layout.addWidget(self.result_label)
        
        self.setLayout(self.layout)
        
        self.button.clicked.connect(self.convert_temperature)
    
    def convert_temperature(self):
        try:
            self.result_label.setText(f"{float(self.c_input.text()) * 9 / 5 + 32}°F")
        except ValueError:
            self.result_label.setText("请输入数字!")


app = QApplication(sys.argv)
window = ConverterApp()
window.show()
sys.exit(app.exec())
