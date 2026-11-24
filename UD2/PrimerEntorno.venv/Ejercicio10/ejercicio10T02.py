import sys
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QSlider


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(400, 120)

        self.volumen = QSlider(Qt.Orientation.Horizontal)
        self.volumen.setRange(0, 100)
        self.volumen.setValue(50)

        self.volumen.valueChanged.connect(self.actualizar_volumen)

        self.setCentralWidget(self.volumen)

        # Título correcto desde el inicio
        self.setWindowTitle(f"Volumen: {self.volumen.value()}%")

    @Slot(int)
    def actualizar_volumen(self, valor):
        self.setWindowTitle(f"Volumen: {valor}%")
        print(f"Volumen cambiado a: {valor}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())