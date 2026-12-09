import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout
)
from tarjeta_tarea import TarjetaTarea

app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("Mis tareas")

layout = QVBoxLayout(ventana)

tarea1 = TarjetaTarea(
    "Preparar presentación",
    "Crear las diapositivas del proyecto."
)

tarea2 = TarjetaTarea(
    "Revisar documentación",
    "Comprobar los documentos antes de entregar.",
    "Completada"
)

layout.addWidget(tarea1)
layout.addWidget(tarea2)

ventana.resize(420, 350)
ventana.show()

sys.exit(app.exec())
