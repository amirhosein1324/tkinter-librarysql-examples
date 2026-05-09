import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction

app = QApplication(sys.argv)


main_win = QMainWindow()
main_win.setWindowTitle("Menu Bar")
main_win.resize(400, 300)
def exit_app():
    app.quit()


file_menu = main_win.menuBar().addMenu("File")
file_menu.addAction(QAction("New", main_win))
file_menu.addAction(QAction("Save", main_win))
file_menu.addAction(QAction("Save As", main_win))


edit_menu = main_win.menuBar().addMenu("Edit")
edit_menu.addAction(QAction("Undo", main_win))    
edit_menu.addAction(QAction("Redo", main_win))    


help_menu = main_win.menuBar().addMenu("Help")
help_menu.addAction(QAction("Help", main_win))
exit_action=(QAction("Exit", main_win))
exit_action.triggered.connect(exit)
help_menu.addAction(exit_action)

main_win.show()
sys.exit(app.exec_())