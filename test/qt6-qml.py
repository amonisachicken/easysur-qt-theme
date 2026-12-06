import os
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtQuick import QQuickView
from PySide6.QtCore import QUrl, QTimer
app = QApplication(sys.argv)
from PySide6.QtQuickControls2 import QQuickStyle
QQuickStyle.setStyle('org.kde.desktop')
print('quickstyle', QQuickStyle.name())
v = QQuickView()
v.setResizeMode(QQuickView.SizeRootObjectToView)
v.resize(720, 560)
qml = os.environ.get("QML", os.path.join(os.path.dirname(__file__), "qt6-qml.qml"))
v.setSource(QUrl.fromLocalFile(qml))
print("errors", v.errors())
v.show()
def snap():
    img = v.grabWindow()
    img.save(os.environ.get("OUT", "qml.png"))
    print("saved", img.size()); app.quit()
QTimer.singleShot(800, snap)
app.exec()
