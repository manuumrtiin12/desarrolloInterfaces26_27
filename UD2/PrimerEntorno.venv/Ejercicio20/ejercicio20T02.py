import sys
from pathlib import Path
from PySide6.QtWidgets import (
    QApplication, QColorDialog, QFileDialog, QFontDialog, QHBoxLayout,
    QInputDialog, QMainWindow, QMessageBox, QPushButton, QTextEdit,
    QVBoxLayout, QWidget
)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Editor con preferencias")
        self.resize(720, 420)

        central = QWidget()
        layout = QVBoxLayout(central)
        fila = QHBoxLayout()

        for texto, metodo in [
            ("Abrir", self.abrir),
            ("Guardar", self.guardar),
            ("Color", self.color),
            ("Fuente", self.fuente),
            ("Título", self.titulo),
            ("Vaciar", self.vaciar),
        ]:
            boton = QPushButton(texto)
            boton.clicked.connect(metodo)
            fila.addWidget(boton)

        self.editor = QTextEdit()
        self.editor.setAcceptRichText(False)
        layout.addLayout(fila)
        layout.addWidget(self.editor)
        self.setCentralWidget(central)

    def abrir(self):
        ruta, _ = QFileDialog.getOpenFileName(
            self, "Abrir archivo", "", "Texto (*.txt);;Todos los archivos (*)"
        )
        if ruta:
            self.editor.setPlainText(Path(ruta).read_text(encoding="utf-8"))

    def guardar(self):
        ruta, _ = QFileDialog.getSaveFileName(
            self, "Guardar archivo", "", "Texto (*.txt);;Todos los archivos (*)"
        )
        if ruta:
            Path(ruta).write_text(self.editor.toPlainText(), encoding="utf-8")

    def color(self):
        color = QColorDialog.getColor(parent=self)
        if color.isValid():
            self.editor.setStyleSheet(
                f"QTextEdit {{ color: {color.name()}; }}"
            )

    def fuente(self):
        aceptado, fuente = QFontDialog.getFont(self.editor.font(), self)
        if aceptado:
            self.editor.setFont(fuente)

    def titulo(self):
        texto, aceptado = QInputDialog.getText(
            self, "Título", "Introduce el nuevo título"
        )
        if aceptado and texto.strip():
            self.setWindowTitle(texto.strip())

    def vaciar(self):
        respuesta = QMessageBox.question(
            self, "Vaciar nota", "¿Quieres borrar el texto de esta nota?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            self.editor.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())
