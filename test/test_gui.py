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


def test_list_clears_on_recalculate(qtbot, app_dialog):
    app_dialog.lineEditA.setText("10")
    app_dialog.lineEditB.setText("20")
    app_dialog.pushButton.click()
    assert app_dialog.listWidget.count() == 4

    app_dialog.pushButton.click()
    assert app_dialog.listWidget.count() == 4


def test_full_interaction_cycle(qtbot, app_dialog):
    app_dialog.lineEditA.setFocus()
    qtbot.keyClicks(app_dialog.focusWidget(), "10")
    qtbot.keyClick(app_dialog.focusWidget(), Qt.Key_Tab)
    qtbot.keyClicks(app_dialog.focusWidget(), "20")
    qtbot.mouseClick(app_dialog.pushButton, Qt.LeftButton)

    result = [
        app_dialog.listWidget.item(i).text()
        for i in range(app_dialog.listWidget.count())
    ]
    assert result == ["11", "13", "17", "19"]


@pytest.mark.parametrize(
    "val_a, val_b, expected_text",
    [
        ("", "20", "Значение A должно быть целым числом."),
        ("10", "abc", "Значение B должно быть целым числом."),
        ("0", "20", "A и B должны быть положительными"),
        ("20", "10", "B должно быть не меньше A"),
    ],
)
def test_error_messageboxes(qtbot, app_dialog, val_a, val_b, expected_text):
    app_dialog.lineEditA.setText(val_a)
    app_dialog.lineEditB.setText(val_b)

    seen_message = False
    message_text = ""

    def close_messagebox():
        nonlocal seen_message, message_text
        msgbox = QApplication.activeModalWidget()
        if isinstance(msgbox, QMessageBox):
            seen_message = True
            message_text = msgbox.text()
            msgbox.close()

    QTimer.singleShot(100, close_messagebox)
    app_dialog.pushButton.click()

    assert seen_message, "Окно с сообщением об ошибке не появилось"
    assert message_text == expected_text
