from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout
)
from PySide6.QtCore import Qt, Signal


class TarjetaTarea(QWidget):
    """
    Componente visual para mostrar y gestionar una tarea.

    Muestra un título, una descripción, un estado y botones
    para gestionar la tarea.

    Señales:
        tarea_completada(str): Se emite al completar la tarea
        y envía su título.
    """

    tarea_completada = Signal(str)

    def __init__(self, titulo, descripcion, estado="Pendiente"):
        """
        Inicializa una tarjeta con los datos de una tarea.

        Args:
            titulo (str): Título de la tarea.
            descripcion (str): Descripción de la tarea.
            estado (str): Estado inicial. Por defecto, "Pendiente".
        """
        super().__init__()

        # Crear los widgets
        self.lbl_titulo = QLabel(titulo)
        self.lbl_descripcion = QLabel(descripcion)
        self.lbl_descripcion.setWordWrap(True)
        self.lbl_estado = QLabel(estado)
        self.btn_iniciar = QPushButton("Iniciar tarea")
        self.btn_completar = QPushButton("Completar tarea")

        self.set_estado(estado)

        # Conectar los botones
        self.btn_iniciar.clicked.connect(self.iniciar_tarea)
        self.btn_completar.clicked.connect(self.marcar_completada)

        # Nombres de objeto para QSS
        self.setObjectName("tarjetaTarea")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.lbl_titulo.setObjectName("titulo")
        self.lbl_descripcion.setObjectName("descripcion")
        self.lbl_estado.setObjectName("estado")
        self.btn_iniciar.setObjectName("botonIniciar")
        self.btn_completar.setObjectName("botonCompletar")

        # Organizar el estado y los botones
        layout_inferior = QHBoxLayout()
        layout_inferior.addWidget(self.lbl_estado)
        layout_inferior.addStretch()
        layout_inferior.addWidget(self.btn_iniciar)
        layout_inferior.addWidget(self.btn_completar)

        # Organizar el contenido de la tarjeta
        layout_principal = QVBoxLayout()
        layout_principal.setContentsMargins(15, 15, 15, 15)
        layout_principal.setSpacing(10)
        layout_principal.addWidget(self.lbl_titulo)
        layout_principal.addWidget(self.lbl_descripcion)
        layout_principal.addLayout(layout_inferior)
        self.setLayout(layout_principal)

        self.setStyleSheet("""
            QWidget#tarjetaTarea {
                background-color: white;
                border: 1px solid #cccccc;
                border-radius: 10px;
            }
            QLabel#titulo {
                font-size: 16px;
                font-weight: bold;
                color: #222222;
            }
            QLabel#descripcion {
                font-size: 13px;
                color: #555555;
            }
            QLabel#estado {
                font-size: 12px;
                color: #b45309;
            }
            QPushButton#botonCompletar {
                background-color: #2563eb;
                color: white;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
            QPushButton#botonCompletar:hover {
                background-color: #1d4ed8;
            }
            QPushButton#botonCompletar:disabled {
                background-color: #cccccc;
                color: #666666;
            }
            QPushButton#botonIniciar {
                background-color: #d97706;
                color: white;
                padding: 8px;
                border: none;
                border-radius: 5px;
            }
            QPushButton#botonIniciar:hover {
                background-color: #b45309;
            }
            QPushButton#botonIniciar:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)

    def set_titulo(self, titulo):
        """
        Cambia el título de la tarea.

        Args:
            titulo (str): Nuevo título.
        """
        self.lbl_titulo.setText(titulo)

    def set_descripcion(self, descripcion):
        """
        Cambia la descripción de la tarea.

        Args:
            descripcion (str): Nueva descripción.
        """
        self.lbl_descripcion.setText(descripcion)

    def set_estado(self, estado):
        """
        Actualiza el estado de la tarea.

        Solo se puede iniciar una tarea "Pendiente" y no se
        puede completar una tarea ya "Completada".

        Args:
            estado (str): Nuevo estado de la tarea.
        """
        self.lbl_estado.setText(estado)
        self.btn_completar.setEnabled(estado != "Completada")
        self.btn_iniciar.setEnabled(estado == "Pendiente")

    def set_texto_boton(self, texto):
        """
        Cambia el texto del botón de completar.

        Args:
            texto (str): Nuevo texto del botón.
        """
        self.btn_completar.setText(texto)

    def iniciar_tarea(self):
        """
        Pasa la tarea al estado "En progreso".
        """
        self.set_estado("En progreso")

    def marcar_completada(self):
        """
        Completa la tarea y emite la señal tarea_completada.
        """
        self.set_estado("Completada")
        self.tarea_completada.emit(self.lbl_titulo.text())
