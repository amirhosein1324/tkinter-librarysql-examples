import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QGridLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)


def greet_user():
    name = name_input.text().strip()
    age = age_input.text().strip()
    if name and age:
        greeting_label.setText(f"Hello {name},you are {age} years old")
    else:
        QMessageBox.warning(window, "Error", "please insert your name.")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = QWidget()
    window.setWindowTitle("QGridLayout")
    window.setGeometry(100, 100, 350, 200)

 
    name_label = QLabel("name:")
    name_input = QLineEdit()
    name_input.setPlaceholderText("insert your name...")

    age_label = QLabel("Name:")
    age_input = QLineEdit()
    age_input.setPlaceholderText("insert your age..")

    send_button = QPushButton("Send")
    send_button.clicked.connect(greet_user)

    greeting_label = QLabel("")


    grid = QGridLayout()
    grid.addWidget(name_label, 0, 0)        
    grid.addWidget(name_input, 0, 1)     

    grid.addWidget(age_label, 1, 0)         
    grid.addWidget(age_input, 1, 1)      

    grid.addWidget(send_button, 2, 1)      

    grid.addWidget(greeting_label, 3, 0, 1, 2) 

    window.setLayout(grid)
    window.show()
    sys.exit(app.exec_())