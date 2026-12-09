import sys
from PySide6.QtWidgets import (
    QApplication, QLabel, QMainWindow, QMessageBox,
    QPushButton, QVBoxLayout, QWidget
)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestor de tareas")
        self.resize(450, 180)

        central = QWidget()
        layout = QVBoxLayout(central)
        self.estado = QLabel("Estado de la tarea: pendiente")
        boton = QPushButton("Decidir qué hacer con la tarea")
        boton.clicked.connect(self.decidir)
        layout.addWidget(self.estado)
        layout.addWidget(boton)
        self.setCentralWidget(central)

    def decidir(self):
        caja = QMessageBox(self)
        caja.setWindowTitle("Tarea")
        caja.setText("¿Qué quieres hacer con la tarea «Preparar la memoria»?")

        completar = caja.addButton("Completar", QMessageBox.ButtonRole.AcceptRole)
        posponer = caja.addButton("Posponer", QMessageBox.ButtonRole.ActionRole)
        mantener = caja.addButton(
            "Mantener sin cambios", QMessageBox.ButtonRole.RejectRole
        )

        # Escape o cerrar la ventana equivalen a no cambiar nada
        caja.setEscapeButton(mantener)
        caja.setDefaultButton(mantener)

        caja.exec()
        pulsado = caja.clickedButton()

        if pulsado == completar:
            self.estado.setText("Estado de la tarea: completada")
        elif pulsado == posponer:
            self.estado.setText("Estado de la tarea: pospuesta")
        else:
            self.estado.setText("Estado de la tarea: sin cambios")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
