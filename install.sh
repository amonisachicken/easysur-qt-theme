#!/usr/bin/env bash
# EasySur-Qt user installer. Installs Kvantum themes, qt6ct/qt5ct palettes and
# the easysur-qt helper, then activates the matching Light/Dark variant.
set -euo pipefail

ROOT="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
source "$ROOT/libs/common.sh"

usage() {
  cat <<EOF
Usage: ./install.sh [OPTIONS]

  --no-env             Do not write ~/.config/environment.d/90-easysur-qt.conf
  --native-wayland     Do not force QT_QPA_PLATFORM=xcb (default is global X11)
  --no-x11-global      Alias for --native-wayland
  --no-qt5             Skip the qt5ct profile
  --with-autostart     Install an XDG autostart entry that syncs Light/Dark
  --with-blur          Enable the Gala X11 blur daemon and its autostart
  --theme light|dark   Force a variant (default: auto, follows the GTK theme)
  -h, --help           Show this help

Installs into:
  \$XDG_CONFIG_HOME/Kvantum/EasySur{,Dark}
  \$XDG_CONFIG_HOME/qt6ct, \$XDG_CONFIG_HOME/qt5ct
  \$XDG_DATA_HOME/color-schemes
  \$HOME/.local/bin/easysur-qt
EOF
}

want_env=1
want_x11_global=1
want_qt5=1
want_autostart=0
want_blur=0
theme_opt="auto"

while [ $# -gt 0 ]; do
  case "$1" in
    --no-env) want_env=0 ;;
    --native-wayland|--no-x11-global) want_x11_global=0 ;;
    --no-qt5) want_qt5=0 ;;
    --with-autostart) want_autostart=1 ;;
    --with-blur) want_blur=1 ;;
    --theme) shift; theme_opt="${1:-}"; [ -n "$theme_opt" ] || die "--theme needs a value" ;;
    --theme=*) theme_opt="${1#*=}" ;;
    -h|--help) usage; exit 0 ;;
    *) die "unknown option: $1 (try --help)" ;;
  esac
  shift
done

case "$theme_opt" in
  auto|light|dark) ;;
  *) die "--theme must be light, dark or auto" ;;
esac

msg "EasySur-Qt $VERSION"
msg "config: $CONFIG_HOME"
msg "data:   $DATA_HOME"
msg "desktop: ${XDG_CURRENT_DESKTOP:-unknown} (${XDG_SESSION_TYPE:-unknown})"
case "${XDG_CURRENT_DESKTOP:-}" in
  *[Pp]antheon*|*[Gg][Nn][Oo][Mm][Ee]*) ;;
  *) warn "first-tier scope is Pantheon + GNOME; other GTK desktops are untested" ;;
esac

have_cmd python3 || die "python3 is required"
qt6ct_available || die "qt6ct is required (pacman -S qt6ct)"
kvantum_qt6_available || warn "Kvantum for Qt6 was not found; install the 'kvantum' package"
if [ "$want_qt5" -eq 1 ] && ! qt5ct_available; then
  warn "qt5ct not found; skipping the Qt5 profile"
  want_qt5=0
fi
if [ "$want_qt5" -eq 1 ] && ! kvantum_qt5_available; then
  warn "Kvantum for Qt5 was not found; Qt5 apps will fall back to Fusion"
fi
qqc2_available || warn "qqc2-desktop-style not found; QML apps will use the Basic/Fusion style"
gtk3_dialog_available || warn "GTK3 platform theme not found; file dialogs will not use the GTK dialog"

mkdir -p "$BACKUP_DIR/files" "$STATE_DIR" "$QT6CT_DIR" "$KVANTUM_DIR" "$SCHEMES_DIR" "$BIN_DIR"
touch "$STATE_DIR/install-manifest.txt"

# --- back up files we are about to modify ---
backup_if_needed "$QT6CT_CONF"
backup_if_needed "$QT5CT_CONF"
backup_if_needed "$KVANTUM_CONF"
backup_if_needed "$ENV_FILE"
backup_if_needed "$AUTOSTART_FILE"
backup_if_needed "$KDEGLOBALS"
if [ ! -f "$KDEGLOBALS" ]; then record_installed "$KDEGLOBALS"; fi
if have_cmd konsole; then
  backup_if_needed "$KONSOLERC"
fi

# --- Kvantum themes ---
for src in "$ROOT"/src/Kvantum/*; do
  [ -d "$src" ] || continue
  theme="$(basename "$src")"
  rm -rf "$KVANTUM_DIR/$theme"
  cp -a "$src" "$KVANTUM_DIR/$theme"
  record_installed "$KVANTUM_DIR/$theme"
done

# Solid siblings: same SVG, opaque window/menu config. Kept out of the repo to
# avoid duplicating every SVG; generated at install time.
for old_solid in "$KVANTUM_DIR"/*-solid; do
  [ -d "$old_solid" ] && rm -rf "$old_solid"
done
for theme_dir in "$KVANTUM_DIR"/*; do
  [ -d "$theme_dir" ] || continue
  base="$(basename "$theme_dir")"
  case "$base" in *-solid) continue ;; esac
  solid="$KVANTUM_DIR/$base-solid"
  rm -rf "$solid"
  mkdir -p "$solid"
  cp "$theme_dir/$base.kvconfig" "$solid/$base-solid.kvconfig"
  ln -s "$theme_dir/$base.svg" "$solid/$base-solid.svg"
  sed -i \
    -e 's/^translucent_windows=.*/translucent_windows=false/' \
    -e 's/^blurring=.*/blurring=false/' \
    -e 's/^popup_blurring=.*/popup_blurring=false/' \
    -e 's/^reduce_window_opacity=.*/reduce_window_opacity=0/' \
    -e 's/^reduce_menu_opacity=.*/reduce_menu_opacity=0/' \
    -e 's/^blur_translucent=.*/blur_translucent=false/' \
    "$solid/$base-solid.kvconfig"
  record_installed "$solid"
done

# --- qt6ct / qt5ct palettes ---
for f in "$ROOT"/src/qt6ct/easysur-*.conf; do
  copy_asset "$f" "$QT6CT_DIR/$(basename "$f")"
done
if [ "$want_qt5" -eq 1 ]; then
  for f in "$ROOT"/src/qt5ct/easysur-*.conf; do
    copy_asset "$f" "$QT5CT_DIR/$(basename "$f")"
  done
fi

# --- KDE colour schemes (used by KDE/Qt apps that read them directly) ---
for f in "$ROOT"/src/color-schemes/*.colors; do
  copy_asset "$f" "$SCHEMES_DIR/$(basename "$f")"
done

# --- Konsole profile / colour scheme (only if Konsole is installed) ---
if have_cmd konsole; then
  mkdir -p "$KONSOLE_DIR"
  for f in "$ROOT"/src/konsole/*; do
    copy_asset "$f" "$KONSOLE_DIR/$(basename "$f")"
  done
fi

# --- helper CLI and uninstaller ---
install -Dm755 "$ROOT/src/bin/easysur-qt" "$BIN_DIR/easysur-qt"
record_installed "$BIN_DIR/easysur-qt"
install -Dm755 "$ROOT/libs/qtconfig.py" "$STATE_DIR/qtconfig.py"
install -Dm755 "$ROOT/libs/kdeglobals.py" "$STATE_DIR/kdeglobals.py"
install -Dm755 "$ROOT/src/bin/easysur-qt-blur.py" "$STATE_DIR/easysur-qt-blur.py"
install -Dm755 "$ROOT/uninstall.sh" "$STATE_DIR/uninstall.sh"
install -Dm644 "$ROOT/VERSION" "$STATE_DIR/VERSION"
printf '%s\n' "$BACKUP_DIR" > "$STATE_DIR/last-backup"

# --- configure Qt6CT (preserve fonts/other user settings) ---
if [ ! -f "$QT6CT_CONF" ]; then
  install -Dm644 "$ROOT/src/qt6ct/qt6ct.conf.template" "$QT6CT_CONF"
  record_installed "$QT6CT_CONF"
fi
icon_theme="$(current_icon_theme)"
qt_set "$QT6CT_CONF" Appearance custom_palette true
qt_set "$QT6CT_CONF" Appearance style kvantum
qt_set "$QT6CT_CONF" Appearance icon_theme "$icon_theme"
if gtk3_dialog_available; then
  qt_set "$QT6CT_CONF" Appearance standard_dialogs gtk3
else
  qt_set "$QT6CT_CONF" Appearance standard_dialogs xdgdesktopportal
fi

# --- configure Qt5CT ---
if [ "$want_qt5" -eq 1 ]; then
  if [ ! -f "$QT5CT_CONF" ]; then
    install -Dm644 "$ROOT/src/qt5ct/qt5ct.conf.template" "$QT5CT_CONF"
    record_installed "$QT5CT_CONF"
  fi
  qt_set "$QT5CT_CONF" Appearance custom_palette true
  qt_set "$QT5CT_CONF" Appearance style kvantum
  qt_set "$QT5CT_CONF" Appearance icon_theme "$icon_theme"
  if gtk3_dialog_available; then
    qt_set "$QT5CT_CONF" Appearance standard_dialogs gtk3
  else
    qt_set "$QT5CT_CONF" Appearance standard_dialogs default
  fi
fi

# --- environment.d activation (takes effect at next login) ---
if [ "$want_env" -eq 1 ]; then
  mkdir -p "$ENV_DIR"
  {
    echo "# EasySur-Qt: Qt6 platform theme + Qt Quick Controls style"
    echo "QT_QPA_PLATFORMTHEME=qt6ct"
    if qqc2_available; then
      echo "QT_QUICK_CONTROLS_STYLE=org.kde.desktop"
    fi
    if [ "$want_x11_global" -eq 1 ]; then
      echo "QT_QPA_PLATFORM=xcb"
    fi
  } > "$ENV_FILE"
  record_installed "$ENV_FILE"
  if [ "$want_x11_global" -eq 1 ]; then
    msg "global X11: enabled (all Qt apps; re-login to apply)"
  else
    msg "global X11: disabled (native Wayland for Qt apps)"
  fi
fi

# --- optional autostart watcher for Light/Dark switching ---
if [ "$want_autostart" -eq 1 ]; then
  mkdir -p "$AUTOSTART_DIR"
  cat > "$AUTOSTART_FILE" <<EOF
[Desktop Entry]
Type=Application
Name=EasySur Qt Theme Sync
Comment=Keep the EasySur Qt palette in sync with the Pantheon GTK theme
Exec=$BIN_DIR/easysur-qt watch
Terminal=false
NoDisplay=true
X-GNOME-Autostart-enabled=true
EOF
  record_installed "$AUTOSTART_FILE"
fi

# --- activate the requested variant ---
if [ "$want_blur" -eq 1 ]; then
  "$BIN_DIR/easysur-qt" blur enable || warn "blur daemon could not be enabled"
fi

case "$theme_opt" in
  light) "$BIN_DIR/easysur-qt" light ;;
  dark)  "$BIN_DIR/easysur-qt" dark ;;
  auto)  "$BIN_DIR/easysur-qt" sync || "$BIN_DIR/easysur-qt" light ;;
esac

case ":$PATH:" in
  *":$BIN_DIR:"*) ;;
  *) warn "$BIN_DIR is not in PATH. Use $BIN_DIR/easysur-qt or add: export PATH=\"\$HOME/.local/bin:\$PATH\"" ;;
esac

cat <<EOF

EasySur-Qt is installed.

Next:
  1. Log out and back in, or run:
       export QT_QPA_PLATFORMTHEME=qt6ct
       export QT_QUICK_CONTROLS_STYLE=org.kde.desktop
  2. Launch Qt6 apps normally.
  3. For the full EasySur gradient titlebar use:
       easysur-qt run --x11 <app>
  4. Qt5 apps: easysur-qt run --qt5 <app>
  5. Sync with the GTK theme: easysur-qt sync
  6. Status: easysur-qt status
  7. Uninstall: easysur-qt uninstall

If ~/.local/bin is not in PATH, add it or use the absolute path.
EOF
