import pytest
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QApplication, QMessageBox
from dialog import Dialog


@pytest.fixture
def app_dialog(qtbot):
    dlg = Dialog()
    qtbot.addWidget(dlg)
    dlg.show()
    qtbot.waitExposed(dlg)
    return dlg


def test_input_line_edit_a(qtbot, app_dialog):
    qtbot.mouseClick(app_dialog.lineEditA, Qt.LeftButton)
    qtbot.keyClicks(app_dialog.lineEditA, "123")
    assert app_dialog.lineEditA.text() == "123"
    app_dialog.lineEditA.clear()


def test_input_line_edit_b(qtbot, app_dialog):
    qtbot.mouseClick(app_dialog.lineEditB, Qt.LeftButton)
    qtbot.keyClicks(app_dialog.lineEditB, "456")
    assert app_dialog.lineEditB.text() == "456"
    app_dialog.lineEditB.clear()


def test_push_button_clicked_signal(qtbot, app_dialog):
    app_dialog.pushButton.clicked.disconnect(app_dialog.calculate)
    try:
        with qtbot.waitSignal(app_dialog.pushButton.clicked, timeout=1000):
            qtbot.mouseClick(app_dialog.pushButton, Qt.LeftButton)
    finally:
        app_dialog.pushButton.clicked.connect(app_dialog.calculate)


def test_tab_order(qtbot, app_dialog):
    app_dialog.lineEditA.setFocus()
    assert app_dialog.lineEditA.hasFocus()

    qtbot.keyClick(app_dialog.lineEditA, Qt.Key_Tab)
    assert app_dialog.lineEditB.hasFocus()

    qtbot.keyClick(app_dialog.lineEditB, Qt.Key_Tab)
    assert app_dialog.pushButton.hasFocus()

    qtbot.keyClick(app_dialog.pushButton, Qt.Key_Tab)
    assert app_dialog.listWidget.hasFocus()

    qtbot.keyClick(app_dialog.listWidget, Qt.Key_Tab)
    assert app_dialog.lineEditA.hasFocus()
