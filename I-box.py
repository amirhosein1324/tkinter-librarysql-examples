import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLineEdit,
                             QComboBox, QPushButton, QVBoxLayout, QLabel,QMessageBox)

app = QApplication(sys.argv)


window = QWidget()
window.setWindowTitle("choose your language")
window.resize(350, 200)

name_input = QLineEdit()
name_input.setPlaceholderText("insert your name..")


lang_combo = QComboBox()
lang_combo.addItems(["python","java","c++","golang"])

submit_btn = QPushButton("send")

result_label = QLabel("")

def on_submit(selected):
    name = name_input.text().strip()
    if not name:
        QMessageBox.warning(window , "error"," plaese insert your name...")
        return
    selected = lang_combo.currentText()
    result_label.setText(f"dear {name} , your choise is {selected}.")
   

submit_btn.clicked.connect(on_submit)

layout = QVBoxLayout()
layout.addWidget(name_input)
layout.addWidget(lang_combo)
layout.addWidget(submit_btn)
layout.addWidget(result_label)
layout.addStretch()  
window.setLayout(layout)

window.show()
sys.exit(app.exec_())