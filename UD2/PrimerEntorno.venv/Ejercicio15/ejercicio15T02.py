import sys
from PySide6.QtCore import Slot
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QStyle, QTextEdit, QToolBar
)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Acciones sincronizadas")
        self.resize(600, 350)

        self.editor = QTextEdit()
        self.setCentralWidget(self.editor)

        icono = self.style().standardIcon(QStyle.StandardPixmap.SP_FileIcon)
        self.nueva = QAction(icono, "&Nueva nota", self)
        self.nueva.setShortcut(QKeySequence.StandardKey.New)
        self.nueva.setToolTip("Crear una nota vacía")
        self.nueva.setStatusTip("Borra el contenido del editor")
        self.nueva.triggered.connect(self.editor.clear)

        self.bloquear = QAction("&Bloquear nueva nota", self)
        self.bloquear.setCheckable(True)
        self.bloquear.toggled.connect(self.alternar_bloqueo)

        menu = self.menuBar().addMenu("&Archivo")
        menu.addAction(self.nueva)
        menu.addAction(self.bloquear)

        barra = QToolBar("Edición", self)
        barra.addAction(self.nueva)
        self.addToolBar(barra)

        self.statusBar()  # crea la barra de estado para ver el statusTip

    @Slot(bool)
    def alternar_bloqueo(self, bloqueada):
        self.nueva.setEnabled(not bloqueada)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
