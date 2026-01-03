import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import SnapRestoreApp
from ui.style import DIT_STYLE

def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(DIT_STYLE)
    window = SnapRestoreApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
