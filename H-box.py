import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)

def greet_user():
    name = name_input.text().strip()
    if name:
        greeting_label.setText(f"hello dear {name}")
    else:
        QMessageBox.warning(window, "error", "please insert your name.")

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = QWidget()
    window.setWindowTitle("QHBoxLayout")
    window.setGeometry(100, 100, 500, 100)  

    name_input = QLineEdit()
    name_input.setPlaceholderText("insert your name...")

    send_button = QPushButton("send")
    send_button.clicked.connect(greet_user)

    greeting_label = QLabel("")

    
    hbox = QHBoxLayout()
    hbox.addWidget(name_input)
    hbox.addWidget(send_button)
    hbox.addWidget(greeting_label)
    hbox.addStretch()

    window.setLayout(hbox)
    window.show()
    sys.exit(app.exec_())