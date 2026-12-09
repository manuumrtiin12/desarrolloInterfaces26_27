import sys
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QApplication, QMainWindow, QTextEdit


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Menú Archivo")
        self.resize(500, 300)

        self.editor = QTextEdit()
        self.setCentralWidget(self.editor)

        nueva = QAction("&Nueva nota", self)
        nueva.setShortcut(QKeySequence.StandardKey.New)
        nueva.triggered.connect(self.editor.clear)

        salir = QAction("&Salir", self)
        salir.setShortcut(QKeySequence("Ctrl+Q"))
        salir.triggered.connect(self.close)

        menu = self.menuBar().addMenu("&Archivo")
        menu.addAction(nueva)
        menu.addSeparator()
        menu.addAction(salir)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
