
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QCheckBox
from PySide6.QtCore import Slot


class Ventana(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Notificaciones desactivadas")

        self.checkbox = QCheckBox("Activar notificaciones")

        self.checkbox.setChecked(False)

        self.checkbox.toggled.connect(self.cambiar_notificaciones)

        self.setCentralWidget(self.checkbox)

    @Slot(bool)
    def cambiar_notificaciones(self, estado):

        if estado:
            self.setWindowTitle("Notificaciones activadas")
            print("Notificaciones activadas")
        else:
            self.setWindowTitle("Notificaciones desactivadas")
            print("Notificaciones desactivadas")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = Ventana()
    ventana.show()

    sys.exit(app.exec())
