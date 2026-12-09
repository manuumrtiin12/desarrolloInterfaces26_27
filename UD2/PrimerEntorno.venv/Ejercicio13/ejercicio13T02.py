import sys
from PySide6.QtWidgets import (
    QApplication, QFormLayout, QHBoxLayout, QLabel, QLineEdit,
    QMainWindow, QPushButton, QTextEdit, QVBoxLayout, QWidget
)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Interfaz por zonas")
        self.resize(700, 400)

        central = QWidget()
        principal = QVBoxLayout(central)

        # Zona superior: cabecera
        principal.addWidget(QLabel("AulaPlan"))

        # Zona central: menú lateral + contenido
        cuerpo = QHBoxLayout()

        menu = QWidget()
        columna = QVBoxLayout(menu)
        for texto in ["Inicio", "Proyectos", "Ajustes"]:
            columna.addWidget(QPushButton(texto))
        columna.addStretch()

        contenido = QWidget()
        formulario = QFormLayout(contenido)
        formulario.addRow("&Nombre", QLineEdit())
        formulario.addRow("&Responsable", QLineEdit())
        formulario.addRow("&Descripción", QTextEdit())

        cuerpo.addWidget(menu, 1)
        cuerpo.addWidget(contenido, 3)
        principal.addLayout(cuerpo, 1)

        # Zona inferior: botones a la derecha
        fila = QHBoxLayout()
        fila.addStretch()
        fila.addWidget(QPushButton("Cancelar"))
        fila.addWidget(QPushButton("Guardar"))
        principal.addLayout(fila)

        self.setCentralWidget(central)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
