
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QComboBox
from PySide6.QtCore import Slot


class Ventana(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Seleccionar tecnología")

        # Crear el desplegable
        self.combo = QComboBox()

        # Añadir tecnologías con su identificador
        self.combo.addItem("Python", "PY")
        self.combo.addItem("Java", "JV")
        self.combo.addItem("JavaScript", "JS")
        self.combo.addItem("C++", "CPP")
        self.combo.addItem("PHP", "PHP")
        self.combo.addItem("C#", "CS")

        self.combo.currentIndexChanged.connect(self.cambiar_tecnologia)

        self.setCentralWidget(self.combo)

        self.cambiar_tecnologia(self.combo.currentIndex())

    @Slot(int)
    def cambiar_tecnologia(self, indice):

        tecnologia = self.combo.currentText()
        identificador = self.combo.currentData()

        self.setWindowTitle("Tecnología seleccionada: " + tecnologia)

        print("Índice:", indice)
        print("Identificador:", identificador)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = Ventana()
    ventana.show()

    sys.exit(app.exec())
