import sys
import qdarkstyle

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QPushButton,
    QSizePolicy, QFrame, QAction
)
from PyQt5.QtCore import Qt


class ColorCell(QFrame):
    def __init__(self, color):
        super().__init__()
        self.setStyleSheet(f"""
            QFrame {{
                background-color: {color};
                border: 1px solid #444;
                border-radius: 4px;
            }}
        """)
        self.setMinimumSize(60, 60)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Menu + Fixed Sidebar + Grid")
        self.resize(1000, 700)

        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")
        edit_menu = menu_bar.addMenu("Edit")
        help_menu = menu_bar.addMenu("Help")

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        about_action = QAction("About", self)
        help_menu.addAction(about_action)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)

        content_layout = QHBoxLayout()
        main_layout.addLayout(content_layout)

        left_panel = QWidget()
        left_panel.setFixedWidth(200)
        left_panel.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)

        left_layout = QVBoxLayout(left_panel)
        left_layout.setAlignment(Qt.AlignTop)

        for i in range(5):
            btn = QPushButton(f"Tool {i+1}")
            btn.setFixedHeight(40)
            left_layout.addWidget(btn)

        left_layout.addStretch()

        content_layout.addWidget(left_panel)

        right_panel = QWidget()
        right_panel.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        grid = QGridLayout(right_panel)
        grid.setSpacing(8)

        colors = [
            "#ff595e", "#ffca3a", "#8ac926", "#1982c4",
            "#6a4c93", "#f72585", "#b5179e", "#7209b7",
            "#560bad", "#480ca8", "#3a0ca3", "#3f37c9"
        ]

        row = 0
        col = 0
        for color in colors:
            cell = ColorCell(color)
            grid.addWidget(cell, row, col)

            col += 1
            if col == 4:
                col = 0
                row += 1

        content_layout.addWidget(right_panel)

        content_layout.setStretch(0, 0)
        content_layout.setStretch(1, 1)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    app.setStyleSheet(qdarkstyle.load_stylesheet_pyqt5())

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
