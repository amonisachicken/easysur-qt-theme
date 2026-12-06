#!/usr/bin/env bash
# Remove an EasySur-Qt user install and restore the files it replaced.
set -euo pipefail

ROOT="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
DATA_HOME="${XDG_DATA_HOME:-$HOME/.local/share}"

if [ -f "$ROOT/last-backup" ] && [ -f "$ROOT/install-manifest.txt" ]; then
  STATE_DIR="$ROOT"
else
  STATE_DIR="$DATA_HOME/easysur-qt"
fi

msg()  { printf '\033[1;34m[easysur-qt]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[easysur-qt] warning:\033[0m %s\n' "$*" >&2; }

if [ ! -d "$STATE_DIR" ]; then
  warn "no EasySur-Qt install found at $STATE_DIR"
  exit 0
fi

BACKUP_DIR=""
if [ -f "$STATE_DIR/last-backup" ]; then
  BACKUP_DIR="$(cat "$STATE_DIR/last-backup")"
fi

# Stop the blur daemon and clear its X11 hints before removing the script.
if [ -f "$STATE_DIR/blur.pid" ]; then
  kill "$(cat "$STATE_DIR/blur.pid" 2>/dev/null)" 2>/dev/null || true
  sleep 0.2
fi
if [ -f "$STATE_DIR/easysur-qt-blur.py" ] && [ -n "${DISPLAY:-}" ]; then
  python3 "$STATE_DIR/easysur-qt-blur.py" --clear >/dev/null 2>&1 || true
fi

msg "removing installed files"
if [ -f "$STATE_DIR/install-manifest.txt" ]; then
  while IFS= read -r path; do
    [ -n "$path" ] || continue
    rm -rf "$path"
  done < "$STATE_DIR/install-manifest.txt"
fi

if [ -n "$BACKUP_DIR" ] && [ -f "$BACKUP_DIR/manifest.tsv" ]; then
  msg "restoring previous configuration"
  while IFS=$'\t' read -r action original name; do
    [ -n "${action:-}" ] || continue
    case "$action" in
      RESTORE)
        mkdir -p "$(dirname "$original")"
        cp -a "$BACKUP_DIR/files/$name" "$original"
        ;;
      MISSING)
        rm -rf "$original"
        ;;
    esac
  done < "$BACKUP_DIR/manifest.tsv"
fi

# Restore desktop-file overrides created by `easysur-qt override`.
if [ -d "$STATE_DIR/overrides" ]; then
  for backup in "$STATE_DIR/overrides"/*; do
    [ -f "$backup" ] || continue
    base="$(basename "$backup")"
    dest="${XDG_DATA_HOME:-$HOME/.local/share}/applications/$base"
    mkdir -p "$(dirname "$dest")"
    cp -a "$backup" "$dest"
  done
fi

# The state directory also holds the backups, so remove it last.
rm -rf "$STATE_DIR"
msg "EasySur-Qt removed."
