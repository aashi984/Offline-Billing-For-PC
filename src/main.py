# src/main.py
import sys
from PyQt6.QtWidgets import QApplication
from src.db import engine, Base
# relative import of UI will be src.ui.main_window but keep path correct
from src.ui.main_window import MainWindow

def main():
    # create DB tables if they don't exist
    Base.metadata.create_all(bind=engine)

    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
