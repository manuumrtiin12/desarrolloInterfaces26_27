import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout
)
from componentes.tarjeta_tarea import TarjetaTarea


app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Plan de estudio")
layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Estudiar Python",
    "Repasar clases y objetos"
)

tarea2 = TarjetaTarea(
    "Practicar PySide6",
    "Crear una interfaz con widgets"
)

tarea3 = TarjetaTarea(
    "Hacer deporte",
    "Salir a correr media hora"
)

tarea3.set_texto_boton("Hecho")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

ventana.resize(420, 450)
ventana.show()

sys.exit(app.exec())
