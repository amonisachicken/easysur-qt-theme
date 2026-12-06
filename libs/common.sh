#!/usr/bin/env bash
# Shared paths/helpers for EasySur-Qt (sourced, not executed).

VERSION="$(cat "${ROOT}/VERSION")"
CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
DATA_HOME="${XDG_DATA_HOME:-$HOME/.local/share}"
BIN_DIR="$HOME/.local/bin"
STATE_DIR="$DATA_HOME/easysur-qt"
# Originals are saved once and kept across re-installs.
BACKUP_DIR="$STATE_DIR/original"

QT6CT_DIR="$CONFIG_HOME/qt6ct"
QT5CT_DIR="$CONFIG_HOME/qt5ct"
QT6CT_CONF="$QT6CT_DIR/qt6ct.conf"
QT5CT_CONF="$QT5CT_DIR/qt5ct.conf"
KVANTUM_DIR="$CONFIG_HOME/Kvantum"
KVANTUM_CONF="$KVANTUM_DIR/kvantum.kvconfig"
SCHEMES_DIR="$DATA_HOME/color-schemes"
ENV_DIR="$CONFIG_HOME/environment.d"
ENV_FILE="$ENV_DIR/90-easysur-qt.conf"
KDEGLOBALS="$CONFIG_HOME/kdeglobals"
KONSOLERC="$CONFIG_HOME/konsolerc"
KONSOLE_DIR="$DATA_HOME/konsole"
AUTOSTART_DIR="$CONFIG_HOME/autostart"
AUTOSTART_FILE="$AUTOSTART_DIR/easysur-qt-watch.desktop"

QT6_PALETTE_LIGHT="$QT6CT_DIR/easysur-light.conf"
QT6_PALETTE_DARK="$QT6CT_DIR/easysur-dark.conf"
QT5_PALETTE_LIGHT="$QT5CT_DIR/easysur-light.conf"
QT5_PALETTE_DARK="$QT5CT_DIR/easysur-dark.conf"

msg()  { printf '\033[1;34m[easysur-qt]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[easysur-qt] warning:\033[0m %s\n' "$*" >&2; }
die()  { printf '\033[1;31m[easysur-qt] error:\033[0m %s\n' "$*" >&2; exit 1; }

qt_set() {
  python3 "$ROOT/libs/qtconfig.py" set "$1" "$2" "$3" "$4"
}
qt_get() {
  python3 "$ROOT/libs/qtconfig.py" get "$1" "$2" "$3"
}
qt_rm() {
  python3 "$ROOT/libs/qtconfig.py" remove "$1" "$2" "$3"
}

record_backup() {
  # record_backup ORIGINAL_PATH
  local original="$1"
  mkdir -p "$BACKUP_DIR/files"
  if [ -e "$original" ] || [ -L "$original" ]; then
    local name
    name="$(printf '%s' "$original" | sha256sum | cut -c1-16)"
    cp -a "$original" "$BACKUP_DIR/files/$name"
    printf 'RESTORE\t%s\t%s\n' "$original" "$name" >> "$BACKUP_DIR/manifest.tsv"
  else
    printf 'MISSING\t%s\t-\n' "$original" >> "$BACKUP_DIR/manifest.tsv"
  fi
}

backup_if_needed() {
  # back up a file once per install run
  local file="$1"
  if [ ! -f "$BACKUP_DIR/manifest.tsv" ] || ! cut -f2 "$BACKUP_DIR/manifest.tsv" | grep -qxF "$file"; then
    record_backup "$file"
  fi
}

record_installed() {
  # record_installed PATH
  mkdir -p "$STATE_DIR"
  printf '%s\n' "$1" >> "$STATE_DIR/install-manifest.txt"
}

copy_asset() {
  # copy_asset SRC DST
  mkdir -p "$(dirname "$2")"
  cp -a "$1" "$2"
  record_installed "$2"
}

have_cmd() { command -v "$1" >/dev/null 2>&1; }

qt6ct_available() {
  have_cmd qt6ct || [ -f /usr/lib/qt6/plugins/platformthemes/libqt6ct.so ]
}
qt5ct_available() {
  have_cmd qt5ct || [ -f /usr/lib/qt/plugins/platformthemes/libqt5ct.so ] || [ -f /usr/lib/qt5/plugins/platformthemes/libqt5ct.so ]
}
kvantum_qt6_available() {
  [ -f /usr/lib/qt6/plugins/styles/libkvantum.so ] || have_cmd kvantummanager
}
kvantum_qt5_available() {
  [ -f /usr/lib/qt/plugins/styles/libkvantum.so ] || [ -f /usr/lib/qt5/plugins/styles/libkvantum.so ]
}
qqc2_available() {
  [ -f /usr/lib/qt6/qml/org/kde/desktop/qmldir ]
}
gtk3_dialog_available() {
  [ -f /usr/lib/qt6/plugins/platformthemes/libqgtk3.so ] || [ -f /usr/lib/qt/plugins/platformthemes/libqgtk3.so ] || [ -f /usr/lib/qt5/plugins/platformthemes/libqgtk3.so ]
}

current_icon_theme() {
  local icon=""
  if have_cmd gsettings; then
    icon="$(gsettings get org.gnome.desktop.interface icon-theme 2>/dev/null | tr -d "'" || true)"
  fi
  printf '%s\n' "${icon:-WhiteSur-light}"
}
