import os.path

from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget, QLineEdit, QPushButton, QMessageBox
import sys


class DataEntryTest(QWidget):
    
    def __init__(self):
        super().__init__()
        
        self.layout = QVBoxLayout()
        self.setWindowTitle("Data Entry Tool")
        self.setGeometry(1200, 100, 300, 100)
        
        self.input_first_name = QLineEdit()
        self.input_first_name.setPlaceholderText("Input your first name...")
        self.input_first_name.returnPressed.connect(self.submit_button.click())
        
        self.input_last_name = QLineEdit()
        self.input_last_name.setPlaceholderText("Input your last name...")
        self.input_last_name.returnPressed.connect(self.submit_button.click())
        
        self.submit_button = QPushButton("Submit")
        
        self.layout.addWidget(self.input_first_name)
        self.layout.addWidget(self.input_last_name)
        self.layout.addWidget(self.submit_button)
        
        self.setLayout(self.layout)
        
        self.submit_button.clicked.connect(self.submit)
    
    def submit(self, instance):
        first_name = self.input_first_name.text()
        last_name = self.input_last_name.text()
        
        if os.path.isfile("files/names_test.csv"):
            with open("files/names_test.csv", "a") as file:
                file.write(f"{first_name},{last_name}\n")
        else:
            with open("files/names_test.csv", "w") as file:
                file.write("First Name, Last Name\n")
                file.write(f"{first_name},{last_name}\n")
        
        self.input_first_name.clear()
        self.input_last_name.clear()
        
        QMessageBox.information(self, "Success", "Name has been added to the CSV file.")


app = QApplication(sys.argv)
window = DataEntryTest()
window.show()
app.exit(app.exec())
