import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QScrollArea
)
from tarjeta_tarea import TarjetaTarea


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
    "Comprobar los documentos antes de entregar.",
    "Completada"
)

tarea3 = TarjetaTarea(
    "Preparar examen",
    "Resolver los ejercicios de repaso.",
    "En progreso"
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
    "Mandar el informe semanal.",
    "Completada"
)

tarea7 = TarjetaTarea(
    "Reunión de equipo",
    "Preparar los puntos a tratar.",
    "En progreso"
)

tarea8 = TarjetaTarea(
    "Actualizar proyecto",
    "Guardar los últimos cambios."
)

tarea1.set_titulo("Presentación de la UD3")
tarea4.set_estado("En progreso")
tarea5.set_texto_boton("Terminar")

layout.addWidget(tarea1)
layout.addWidget(tarea2)
layout.addWidget(tarea3)
layout.addWidget(tarea4)
layout.addWidget(tarea5)
layout.addWidget(tarea6)
layout.addWidget(tarea7)
layout.addWidget(tarea8)

# Área con desplazamiento
scroll = QScrollArea()
scroll.setWidgetResizable(True)
scroll.setWidget(contenedor)

ventana = QWidget()
ventana.setWindowTitle("Mis tareas")
layout_ventana = QVBoxLayout(ventana)
layout_ventana.addWidget(scroll)

ventana.resize(420, 450)
ventana.show()

sys.exit(app.exec())
