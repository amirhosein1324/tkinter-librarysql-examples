import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)

app = QApplication(sys.argv)
win = QWidget()


hbox = QHBoxLayout()
hbox.addWidget(QPushButton("A"))
hbox.addWidget(QPushButton("B"))
hbox.addWidget(QPushButton("C"))

win.setLayout(hbox)
win.setWindowTitle("H-box Example")
win.show()
sys.exit(app.exec_())
