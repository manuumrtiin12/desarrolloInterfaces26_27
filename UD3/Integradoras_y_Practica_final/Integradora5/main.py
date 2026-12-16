import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QScrollArea
)
from PySide6.QtCore import Slot
from componentes.tarjeta_tarea import TarjetaTarea


total_completadas = 0


@Slot(str)
def mostrar_tarea_completada(titulo):
    global total_completadas
    total_completadas = total_completadas + 1
    lbl_contador.setText(f"Tareas completadas: {total_completadas}")
    lbl_mensaje.setText(f"Última tarea completada: {titulo}")


app = QApplication(sys.argv)

# Widget que contiene las tarjetas
contenedor = QWidget()
layout = QVBoxLayout(contenedor)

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

tarea4 = TarjetaTarea(
    "Estudiar Python",
    "Repasar clases y objetos."
)

tarea5 = TarjetaTarea(
    "Practicar PySide6",
    "Crear una interfaz con widgets."
)

tarea6 = TarjetaTarea(
    "Enviar informe",
    "Mandar el informe semanal."
)

tarea7 = TarjetaTarea(
    "Reunión de equipo",
    "Preparar los puntos a tratar."
)

tarea8 = TarjetaTarea(
    "Actualizar proyecto",
    "Guardar los últimos cambios."
)

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)
layout.addWidget(tarea4)
layout.addWidget(tarea5)
layout.addWidget(tarea6)
layout.addWidget(tarea7)
layout.addWidget(tarea8)

tarea1.tarea_completada.connect(mostrar_tarea_completada)
tarea2.tarea_completada.connect(mostrar_tarea_completada)
tarea3.tarea_completada.connect(mostrar_tarea_completada)
tarea4.tarea_completada.connect(mostrar_tarea_completada)
tarea5.tarea_completada.connect(mostrar_tarea_completada)
tarea6.tarea_completada.connect(mostrar_tarea_completada)
tarea7.tarea_completada.connect(mostrar_tarea_completada)
tarea8.tarea_completada.connect(mostrar_tarea_completada)

# Área con desplazamiento
scroll = QScrollArea()
scroll.setWidgetResizable(True)
scroll.setWidget(contenedor)

ventana = QWidget()
ventana.setWindowTitle("Mis tareas")
layout_ventana = QVBoxLayout(ventana)
layout_ventana.addWidget(scroll)

lbl_contador = QLabel("Tareas completadas: 0")
layout_ventana.addWidget(lbl_contador)

lbl_mensaje = QLabel("Todavía no se ha completado ninguna tarea")
layout_ventana.addWidget(lbl_mensaje)

ventana.resize(420, 450)
ventana.show()

sys.exit(app.exec())
