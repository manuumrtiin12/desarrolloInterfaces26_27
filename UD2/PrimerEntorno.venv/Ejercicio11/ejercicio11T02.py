import sys
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QSlider, QProgressBar,
    QWidget, QVBoxLayout
)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Simulador de progreso")
        self.resize(400, 150)

        self.deslizador = QSlider(Qt.Orientation.Horizontal)
        self.deslizador.setRange(0, 100)
        self.deslizador.setValue(0)

        self.progreso = QProgressBar()
        self.progreso.setRange(0, 100)
        self.progreso.setValue(0)
        self.progreso.setFormat("Progreso: %p %")

        # Conexión directa entre dos widgets
        self.deslizador.valueChanged.connect(self.progreso.setValue)

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(self.deslizador)
        layout.addWidget(self.progreso)
        self.setCentralWidget(central)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())