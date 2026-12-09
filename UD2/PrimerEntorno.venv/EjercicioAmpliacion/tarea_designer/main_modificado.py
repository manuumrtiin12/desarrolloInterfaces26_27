import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_ventana_modificada import Ui_MainWindow


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btnRevisar.clicked.connect(self.revisar)
        self.ui.txtNombre.returnPressed.connect(self.revisar)

    def revisar(self):
        nombre = self.ui.txtNombre.text().strip()

        if not nombre:
            self.ui.lblResultado.setText(
                "Escribe un nombre para continuar"
            )
            self.ui.txtNombre.setFocus()
            return

        categoria = self.ui.cmbCategoria.currentText()

        self.ui.lblResultado.setText(
            f"Proyecto preparado: {nombre} | Categoría: {categoria}"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
