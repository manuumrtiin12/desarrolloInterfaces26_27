import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QScrollArea
)
from PySide6.QtCore import Slot
from componentes.tarjeta_tarea import TarjetaTarea


tareas = [
    ("Preparar presentación",
     "Crear las diapositivas del proyecto."),
    ("Revisar documentación",
     "Comprobar los documentos antes de entregar."),
    ("Preparar examen",
     "Resolver los ejercicios de repaso."),
    ("Estudiar Python",
     "Repasar clases y objetos."),
    ("Practicar PySide6",
     "Crear una interfaz con widgets."),
    ("Enviar informe",
     "Mandar el informe semanal."),
]

total_completadas = 0


@Slot(str)
def mostrar_tarea_completada(titulo):
    global total_completadas
    total_completadas = total_completadas + 1
    lbl_contador.setText(
        f"Tareas completadas: {total_completadas} de {len(tareas)}"
    )
    lbl_ultima.setText(f"Última tarea completada: {titulo}")


app = QApplication(sys.argv)

ventana = QWidget()
ventana.setWindowTitle("TaskBoard – Gestor de tareas")
layout_ventana = QVBoxLayout(ventana)

# Tarjetas
contenedor = QWidget()
layout_tarjetas = QVBoxLayout(contenedor)

for titulo, descripcion in tareas:
    tarjeta = TarjetaTarea(titulo, descripcion)
    tarjeta.tarea_completada.connect(mostrar_tarea_completada)
    layout_tarjetas.addWidget(tarjeta)

# Área con desplazamiento
scroll = QScrollArea()
scroll.setWidgetResizable(True)
scroll.setWidget(contenedor)

lbl_contador = QLabel(f"Tareas completadas: 0 de {len(tareas)}")
lbl_ultima = QLabel("Todavía no se ha completado ninguna tarea")

layout_ventana.addWidget(scroll)
layout_ventana.addWidget(lbl_contador)
layout_ventana.addWidget(lbl_ultima)

ventana.resize(450, 500)
ventana.show()

sys.exit(app.exec())
