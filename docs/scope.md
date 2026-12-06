# EasySur-Qt scope

## Goal

Make **native KDE/Qt applications** look consistent with the
[EasySur GTK theme](https://github.com/amonisachicken/easysur-gtk-theme) on
**Pantheon**.

This is a Qt-layer companion to EasySur GTK, not a standalone desktop theme.

## Tiers

- **First tier — supported**: Pantheon / Gala.
- **Second tier — content compatibility**: GNOME / Mutter. The Qt content,
  icons and file dialogs work; GNOME 51 draws both X11 and Wayland window frames
  with Adwaita, so neither gets the EasySur gradient titlebar. This is documented
  as a platform limitation, not a first-tier promise.
- Other GTK desktops are untested and not a target.

## In scope

- Native distribution packages: Qt 6 and Qt 5 apps, plus KDE apps.
- Content styling: Kvantum, qt6ct/qt5ct palettes, accents, Nord/solid modes,
  `kdeglobals`, icon theme, fonts, GTK file dialogs, Konsole profile,
  Kcalc/Krita-specific handling.
- Pantheon window integration: Gala X11/XWayland server-side frames via EasySur's
  Metacity assets; per-app or batch X11 overrides where the gradient titlebar
  matters.
- Gala-only real background blur via `_MUTTER_HINTS`.
- Light/Dark switching, accent, Nord, solid, and GTK theme/icon synchronization.
- Installer, uninstaller, backups, CLI (`easysur-qt`).

## Out of scope

- KDE Plasma as a desktop: Aurorae, KWin, Plasma desktop theme, SDDM, global themes.
- Flatpak / Snap / AppImage sandbox injection.
- A native-Wayland Qt decoration or background-effect plugin.
- EasySur titlebars on GNOME (Mutter 51 ignores Metacity themes for X11 frames).
- Bundling icon/cursor/wallpaper themes.

## Policies

- **Titlebar**: Pantheon X11 gets EasySur frames through Gala; Pantheon native
  Wayland keeps Qt Adwaita CSD. On GNOME, accept Adwaita frames/CSD and only
  promise content consistency.
- **Blur**: Gala only. GNOME/Mutter has no equivalent request; no fake frosted
  fallback.
- **KDE apps**: treated as Qt applications. Their `kdeglobals`, KStyleManager,
  icons and Konsole profile are integrated; no Plasma components are used.
- **Native only**: no sandboxed package formats.
