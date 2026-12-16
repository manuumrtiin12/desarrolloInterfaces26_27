import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel
)
from PySide6.QtCore import Slot
from tarjeta_tarea import TarjetaTarea


@Slot(str)
def mostrar_tarea_completada(titulo):
    lbl_mensaje.setText(f"Última tarea completada: {titulo}")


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
    "Comprobar los documentos antes de entregar."
)

tarea3 = TarjetaTarea(
    "Preparar examen",
    "Resolver los ejercicios de repaso."
)

tarea1.set_titulo("Presentación de la UD3")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)

tarea1.tarea_completada.connect(mostrar_tarea_completada)
tarea2.tarea_completada.connect(mostrar_tarea_completada)
tarea3.tarea_completada.connect(mostrar_tarea_completada)

lbl_mensaje = QLabel("Todavía no se ha completado ninguna tarea")
layout.addWidget(lbl_mensaje)

ventana.resize(420, 450)
ventana.show()

sys.exit(app.exec())
