import sys
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QSpinBox


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(400, 150)

        self.participantes = QSpinBox()
        self.participantes.setRange(1, 30)
        self.participantes.setValue(4)
        self.participantes.setSuffix(" personas")

        self.participantes.valueChanged.connect(
            self.actualizar_participantes
        )

        self.setCentralWidget(self.participantes)

        # Título inicial coherente con el valor de partida
        self.actualizar_participantes(self.participantes.value())

    @Slot(int)
    def actualizar_participantes(self, valor):
        self.setWindowTitle(f"Participantes: {valor}")
        print(f"Participantes: {valor}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())