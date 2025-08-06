import os.path

from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
import sys


class DataEntryTool(QWidget):
    
    def __init__(self):
        super().__init__()
        
        self.setGeometry(20, 20, 300, 100)
        self.layout = QVBoxLayout()
        
        self.setWindowTitle("Data Tools")
        
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Enter a name ...")
        
        self.submit_button = QPushButton("Submit")
        
        self.layout.addWidget(self.input_field)
        self.layout.addWidget(self.submit_button)
        
        self.setLayout(self.layout)
        
        self.submit_button.clicked.connect(self.submit_name)
        
    def submit_name(self, instance):
        name = self.input_field.text()
        
        if os.path.isfile("files/names.csv"):
            with open("files/names.csv", "a") as file:
                file.write(f"{name}\n")
        else:
            with open("files/names.csv", "w") as file:
                file.write("name\n")
                file.write(f"{name}\n")
                
        self.input_field.clear()
        QMessageBox.information(self, "Success", "Data has been added to the CSV file.")


app = QApplication(sys.argv)
window = DataEntryTool()
window.show()
sys.exit(app.exec())



