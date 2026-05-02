import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)

def greet_user():
    name = name_input.text().strip()
    if name:
        greeting_label.setText(f"hello dear{name}")
    else:
        QMessageBox.warning(window, "error", "please insert your name")

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = QWidget()
    window.setWindowTitle("QVBoxLayout")
    window.setGeometry(100, 100, 350, 200)

    name_input = QLineEdit()
    name_input.setPlaceholderText("insert your name..")

    send_button = QPushButton("Send")
    send_button.clicked.connect(greet_user)

    greeting_label = QLabel("")

    vbox = QVBoxLayout()
    vbox.addWidget(name_input)
    vbox.addWidget(send_button)
    vbox.addWidget(greeting_label)
    vbox.addStretch()  

    window.setLayout(vbox)
    window.show()
    sys.exit(app.exec_())