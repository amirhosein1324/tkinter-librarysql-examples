import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt


class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login Form with Menu")
        self.setGeometry(200, 200, 400, 250)

        self.init_ui()

    def init_ui(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("File")
        edit_menu = menubar.addMenu("Edit")
        help_menu = menubar.addMenu("Help")

        new_action = QAction("New", self)
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(new_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        copy_action = QAction("Copy", self)
        paste_action = QAction("Paste", self)

        edit_menu.addAction(copy_action)
        edit_menu.addAction(paste_action)

        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)

        help_menu.addAction(about_action)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        self.name_input = QLineEdit()
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)

        form_layout = QFormLayout()
        form_layout.addRow("Name:", self.name_input)
        form_layout.addRow("Password:", self.password_input)

        login_button = QPushButton("Login")
        login_button.clicked.connect(self.handle_login)

        main_layout = QVBoxLayout()
        main_layout.addLayout(form_layout)
        main_layout.addWidget(login_button)
        main_layout.addStretch()

        central_widget.setLayout(main_layout)

    def handle_login(self):
        name = self.name_input.text()
        password = self.password_input.text()

        QMessageBox.information(
            self,
            "Login Info",
            f"Name: {name}\nPassword: {password}"
        )

    def show_about(self):
        QMessageBox.about(
            self,
            "About",
            "This is a simple PyQt5 application with QMainWindow and MenuBar."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())
