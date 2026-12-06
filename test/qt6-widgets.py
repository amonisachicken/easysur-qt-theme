#!/usr/bin/env python3
"""Render a small Qt6 widget gallery for visual checks.

Examples:
  QT_QPA_PLATFORM=offscreen QT_STYLE_OVERRIDE=kvantum \
    python test/qt6-widgets.py --palette light --grab /tmp/light.png
  # or run it for real in the session:
  easysur-qt run --x11 -- python test/qt6-widgets.py
"""
import argparse
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QComboBox, QGridLayout, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QProgressBar, QPushButton, QRadioButton, QSlider,
    QTabWidget, QTableWidget, QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget,
)

LIGHT = {
    QPalette.Window: "#f5f5f5", QPalette.WindowText: "#242424",
    QPalette.Base: "#ffffff", QPalette.AlternateBase: "#fafafa",
    QPalette.Text: "#363636", QPalette.Button: "#ffffff",
    QPalette.ButtonText: "#242424", QPalette.Highlight: "#0860f2",
    QPalette.HighlightedText: "#ffffff", QPalette.ToolTipBase: "#ffffff",
    QPalette.ToolTipText: "#242424", QPalette.PlaceholderText: "#8a8a8a",
}
DARK = {
    QPalette.Window: "#333333", QPalette.WindowText: "#dedede",
    QPalette.Base: "#242424", QPalette.AlternateBase: "#2d2d2d",
    QPalette.Text: "#dadada", QPalette.Button: "#3a3a3a",
    QPalette.ButtonText: "#dedede", QPalette.Highlight: "#0860f2",
    QPalette.HighlightedText: "#ffffff", QPalette.ToolTipBase: "#2a2a2a",
    QPalette.ToolTipText: "#dedede", QPalette.PlaceholderText: "#8a8a8a",
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--palette", choices=("light", "dark"))
    parser.add_argument("--grab")
    args = parser.parse_args()

    app = QApplication(sys.argv)
    app.setApplicationName("easysur-qt-gallery")
    if args.palette:
        pal = QPalette()
        for role, color in (LIGHT if args.palette == "light" else DARK).items():
            pal.setColor(role, QColor(color))
        app.setPalette(pal)

    win = QWidget()
    win.setWindowTitle("EasySur Qt")
    win.resize(900, 620)
    win.setAutoFillBackground(True)
    layout = QVBoxLayout(win)
    layout.setContentsMargins(16, 16, 16, 16)
    layout.setSpacing(10)

    row = QHBoxLayout()
    row.addWidget(QPushButton("Push Button"))
    default = QPushButton("Default")
    default.setDefault(True)
    row.addWidget(default)
    row.addWidget(QPushButton("Disabled"))
    row.addWidget(QLineEdit("Line edit with text"))
    row.addWidget(QComboBox())
    layout.addLayout(row)

    row = QHBoxLayout()
    check = QCheckBox("Checkbox")
    check.setChecked(True)
    row.addWidget(check)
    radio = QRadioButton("Radio")
    radio.setChecked(True)
    row.addWidget(radio)
    row.addWidget(QSlider(Qt.Horizontal))
    progress = QProgressBar()
    progress.setValue(65)
    row.addWidget(progress)
    layout.addLayout(row)

    group = QGroupBox("Group box")
    grid = QGridLayout(group)
    grid.addWidget(QLabel("Label"), 0, 0)
    grid.addWidget(QLineEdit("Value"), 0, 1)
    opt_a = QCheckBox("Option A")
    opt_a.setChecked(True)
    grid.addWidget(opt_a, 1, 0)
    grid.addWidget(QCheckBox("Option B"), 1, 1)
    layout.addWidget(group)

    tabs = QTabWidget()
    page = QWidget()
    page_layout = QVBoxLayout(page)
    page_layout.addWidget(QTextEdit("Text edit\nsecond line\nthird line"))
    tabs.addTab(page, "Widgets")
    table = QTableWidget(4, 3)
    table.setHorizontalHeaderLabels(["Name", "Size", "Kind"])
    for r in range(4):
        for c in range(3):
            table.setItem(r, c, QTableWidgetItem(f"cell {r},{c}"))
    table.selectRow(1)
    tabs.addTab(table, "Table")
    layout.addWidget(tabs, 1)

    win.show()
    for _ in range(3):
        app.processEvents()
    if args.grab:
        win.grab().save(args.grab)
        print("saved", args.grab)
    else:
        app.exec()


if __name__ == "__main__":
    main()
