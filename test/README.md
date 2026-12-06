# Development previews

These scripts are not installed; they need PySide6.

```bash
# Widget gallery: offscreen render with an explicit EasySur palette.
QT_QPA_PLATFORM=offscreen QT_STYLE_OVERRIDE=kvantum \
  python test/qt6-widgets.py --palette light --grab /tmp/easur-light.png
QT_QPA_PLATFORM=offscreen QT_STYLE_OVERRIDE=kvantum \
  python test/qt6-widgets.py --palette dark  --grab /tmp/easur-dark.png

# Real window (use the actual session):
easysur-qt run --x11 -- python test/qt6-widgets.py

# QML. Do not use QT_STYLE_OVERRIDE here: Qt Quick resolves its own style.
QT_QPA_PLATFORM=offscreen QT_QUICK_BACKEND=software \
QT_QPA_PLATFORMTHEME=qt6ct QT_QUICK_CONTROLS_STYLE=org.kde.desktop \
OUT=/tmp/easur-qml.png python test/qt6-qml.py
```

The screenshots in `preview/` were produced with these scripts and with
`import -window` on the X11 frame for the titlebar shots.
