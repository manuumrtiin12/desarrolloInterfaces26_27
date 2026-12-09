import sys
from PySide6.QtWidgets import (
    QApplication, QButtonGroup, QDialog, QDialogButtonBox, QLabel,
    QMainWindow, QPushButton, QRadioButton, QVBoxLayout, QWidget
)


class DialogoModo(QDialog):
    def __init__(self, parent=None, actual="Individual"):
        super().__init__(parent)
        self.setWindowTitle("Modo de trabajo")

        layout = QVBoxLayout(self)
        self.grupo = QButtonGroup(self)
        self.opciones = {}

        for nombre in ["Individual", "Pareja", "Equipo"]:
            radio = QRadioButton(nombre)
            self.grupo.addButton(radio)
            self.opciones[nombre] = radio
            layout.addWidget(radio)

        self.opciones[actual].setChecked(True)

        botones = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        botones.button(QDialogButtonBox.StandardButton.Ok).setText("Aceptar")
        botones.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
        botones.accepted.connect(self.accept)
        botones.rejected.connect(self.reject)
        layout.addWidget(botones)

    def modo(self):
        for nombre, radio in self.opciones.items():
            if radio.isChecked():
                return nombre


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Modo de funcionamiento")
        self.resize(400, 180)
        self.modo = "Individual"

        central = QWidget()
        layout = QVBoxLayout(central)
        self.etiqueta = QLabel(f"Modo actual: {self.modo}")
        boton = QPushButton("Elegir modo")
        boton.clicked.connect(self.abrir_dialogo)
        layout.addWidget(self.etiqueta)
        layout.addWidget(boton)
        self.setCentralWidget(central)

    def abrir_dialogo(self):
        self.dialogo = DialogoModo(self, self.modo)
        self.dialogo.accepted.connect(self.aplicar_modo)
        self.dialogo.open()

    def aplicar_modo(self):
        self.modo = self.dialogo.modo()
        self.etiqueta.setText(f"Modo actual: {self.modo}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
