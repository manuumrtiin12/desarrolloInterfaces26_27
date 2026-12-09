import sys
from PySide6.QtCore import QTimer, Slot
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow, QTextEdit


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Información sin duplicados")
        self.resize(600, 350)

        self.editor = QTextEdit()
        self.setCentralWidget(self.editor)

        # Un único indicador permanente, creado una sola vez
        self.indicador = QLabel("0 caracteres")
        self.statusBar().addPermanentWidget(self.indicador)

        self.editor.textChanged.connect(self.actualizar_contador)

        # Mensaje inicial tras 2 segundos
        QTimer.singleShot(2000, self.mostrar_listo)

        # Mensaje periódico cada 5 segundos
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.recordar_guardado)
        self.temporizador.start(5000)

    @Slot()
    def actualizar_contador(self):
        total = len(self.editor.toPlainText())
        self.indicador.setText(f"{total} caracteres")

    def mostrar_listo(self):
        self.statusBar().showMessage("Listo para trabajar")

    def recordar_guardado(self):
        self.statusBar().showMessage("Recuerda guardar tu nota", 3000)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
