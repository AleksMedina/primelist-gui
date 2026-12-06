from PyQt5 import uic
from PyQt5.QtWidgets import QDialog
from PyQt5.QtCore import pyqtSlot
from primelist import prime_list


class Dialog(QDialog):
    def __init__(self):
        super().__init__(None)
        uic.loadUi("dialog.ui", self)

    @pyqtSlot()
    def calculate(self):
        a = int(self.lineEditA.text())
        b = int(self.lineEditB.text())
        self.listWidget.clear()
        for n in prime_list(a, b):
            self.listWidget.addItem(str(n))