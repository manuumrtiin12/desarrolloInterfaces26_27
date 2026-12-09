import sys
from PySide6.QtWidgets import (
    QApplication, QDialog, QDialogButtonBox, QFormLayout,
    QLabel, QLineEdit, QMainWindow, QMessageBox
)


class Login(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Acceso de prueba")

        formulario = QFormLayout(self)
        self.usuario = QLineEdit()
        self.clave = QLineEdit()
        self.clave.setEchoMode(QLineEdit.EchoMode.Password)

        formulario.addRow("&Usuario", self.usuario)
        formulario.addRow("&Contraseña", self.clave)

        botones = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        botones.button(QDialogButtonBox.StandardButton.Ok).setText("Aceptar")
        botones.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
        botones.accepted.connect(self.validar)
        botones.rejected.connect(self.reject)
        formulario.addRow(botones)

    def validar(self):
        if self.usuario.text() == "admin" and self.clave.text() == "admin":
            self.accept()
        else:
            QMessageBox.warning(
                self, "Acceso denegado", "Usuario o contraseña incorrectos"
            )
            self.clave.clear()
            self.clave.setFocus()


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplicación de demostración")
        self.setCentralWidget(QLabel("¡Has accedido correctamente!"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    login = Login()
    if login.exec() == QDialog.DialogCode.Accepted:
        app.setQuitOnLastWindowClosed(True)
        ventana = Ventana()
        ventana.showMaximized()
        sys.exit(app.exec())
