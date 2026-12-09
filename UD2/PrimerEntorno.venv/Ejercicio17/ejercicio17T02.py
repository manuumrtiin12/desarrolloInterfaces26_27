import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QDockWidget, QLabel, QMainWindow, QTextEdit
)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Espacio de trabajo")
        self.resize(900, 550)

        self.editor = QTextEdit()
        self.setCentralWidget(self.editor)

        # Panel de ayuda a la derecha
        self.dock_ayuda = QDockWidget("Ayuda", self)
        self.dock_ayuda.setWidget(QLabel("Escribe tus notas en el editor."))
        self.dock_ayuda.setAllowedAreas(
            Qt.DockWidgetArea.LeftDockWidgetArea
            | Qt.DockWidgetArea.RightDockWidgetArea
        )
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.dock_ayuda)

        # Panel de registro abajo
        self.dock_registro = QDockWidget("Registro", self)
        self.dock_registro.setWidget(QTextEdit())
        self.dock_registro.setFeatures(
            QDockWidget.DockWidgetFeature.DockWidgetMovable
            | QDockWidget.DockWidgetFeature.DockWidgetFloatable
            | QDockWidget.DockWidgetFeature.DockWidgetClosable
        )
        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, self.dock_registro)

        # Menú Ver para recuperar los paneles
        menu_ver = self.menuBar().addMenu("&Ver")
        menu_ver.addAction(self.dock_ayuda.toggleViewAction())
        menu_ver.addAction(self.dock_registro.toggleViewAction())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
