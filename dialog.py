from PyQt5 import uic
from PyQt5.QtWidgets import QDialog, QMessageBox
from PyQt5.QtCore import pyqtSlot
from primelist import prime_list


STYLE = """
QDialog {
    background-color: #f7f8fa;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 10pt;
    color: #1f2937;
}
QLabel {
    color: #374151;
}
QLineEdit {
    background-color: #ffffff;
    border: 1px solid #d1d5db;
    border-radius: 6px;
    padding: 6px 10px;
}
QLineEdit:focus {
    border: 1px solid #3b82f6;
}
QPushButton {
    background-color: #2563eb;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #1d4ed8;
}
QPushButton:pressed {
    background-color: #1e40af;
}
QListWidget {
    background-color: #ffffff;
    border: 1px solid #d1d5db;
    border-radius: 6px;
    padding: 4px;
}
QListWidget::item {
    padding: 3px 6px;
}
QListWidget::item:selected {
    background-color: #dbeafe;
    color: #1e3a8a;
    border-radius: 4px;
}
"""


class Dialog(QDialog):
    def __init__(self):
        super().__init__(None)
        uic.loadUi("dialog.ui", self)
        self.setStyleSheet(STYLE)

        if self.layout() is not None:
            self.layout().setContentsMargins(20, 20, 20, 20)
            self.layout().setSpacing(12)

    @pyqtSlot()
    def calculate(self):
        try:
            a = int(self.lineEditA.text())
        except ValueError:
            QMessageBox.critical(self, "Ошибка", "Значение A должно быть целым числом.")
            return
        try:
            b = int(self.lineEditB.text())
        except ValueError:
            QMessageBox.critical(self, "Ошибка", "Значение B должно быть целым числом.")
            return
        if a <= 0 or b <= 0:
            QMessageBox.critical(
                self,
                "Ошибка",
                "Значения A и B должны быть натуральными числами (больше нуля).",
            )
            return
        if a > b:
            QMessageBox.critical(
                self,
                "Ошибка",
                "Верхняя граница B не может быть меньше нижней границы A.",
            )
            return
        self.listWidget.clear()
        for n in prime_list(a, b):
            self.listWidget.addItem(str(n))