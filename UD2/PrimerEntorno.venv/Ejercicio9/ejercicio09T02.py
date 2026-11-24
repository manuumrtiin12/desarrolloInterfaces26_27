import sys
from PySide6.QtCore import QDate, Slot
from PySide6.QtWidgets import QApplication, QMainWindow, QDateEdit


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()

        self.resize(400, 150)

        self.fecha = QDateEdit()
        self.fecha.setDate(QDate.currentDate())
        self.fecha.setCalendarPopup(True)
        self.fecha.setDisplayFormat("dd/MM/yyyy")

        self.fecha.dateChanged.connect(self.actualizar_fecha)

        self.setCentralWidget(self.fecha)

        self.actualizar_fecha(self.fecha.date())

    @Slot(QDate)
    def actualizar_fecha(self, fecha):
        texto = fecha.toString("dd/MM/yyyy")
        self.setWindowTitle(f"Fecha de entrega: {texto}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())