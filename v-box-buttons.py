import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)

app = QApplication(sys.argv)
win = QWidget()


vbox = QVBoxLayout()
vbox.addWidget(QPushButton("A"))
vbox.addWidget(QPushButton("B"))
vbox.addWidget(QPushButton("C"))

win.setLayout(vbox)
win.setWindowTitle("V-box Example")
win.show()
sys.exit(app.exec_())
