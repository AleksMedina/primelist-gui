import os
import sys
from PyQt5.QtCore import QLocale, QTranslator
from PyQt5.QtWidgets import QApplication
from dialog import Dialog

if __name__ == "__main__":
    app = QApplication(sys.argv)

    translator = QTranslator()
    locale = QLocale.system()
    i18n_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")
    if translator.load(locale, "primelist", "_", i18n_dir):
        app.installTranslator(translator)

    dlg = Dialog()
    dlg.show()
    sys.exit(app.exec_())
