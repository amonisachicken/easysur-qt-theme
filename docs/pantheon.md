# Pantheon compatibility

Pantheon/Gala is the **primary target** of EasySur-Qt. The goal is that a normal
Pantheon installation with native distribution packages gets a consistent Qt /
KDE-app layer without hand-tuning.

## Target baseline

- Pantheon session on Gala (Wayland or X11)
- [EasySur GTK theme](https://github.com/amonisachicken/easysur-gtk-theme)
  installed and selected
- WhiteSur icon theme installed (the Qt layer assumes it)
- Native Arch/CachyOS packages: `kvantum`, `qt6ct`, `qt5ct`,
  `qqc2-desktop-style`; `kvantum-qt5` is strongly recommended
- No Flatpak/Snap/AppImage support

## Matrix

| Layer | Status | Notes |
|:--|:--|:--|
| Qt6 Widgets | OK | Kvantum + qt6ct |
| Qt Quick / QML | OK | `qqc2-desktop-style` + `kdeglobals` |
| KDE apps (native) | OK | Gwenview, Konsole, Kcalc, Koko, Smb4K; Krita partial |
| Qt5 apps | OK | `kvantum-qt5` + `qt5ct`; batch `override --qt5` for menu apps |
| Konsole | OK | Light/Dark profile |
| Kcalc | OK | Fusion override for its custom keypad |
| Gala X11 titlebar | Default | global `QT_QPA_PLATFORM=xcb`; `--native-wayland` opts out |
| Gala blur | OK | X11 `_MUTTER_HINTS` daemon |
| Native Wayland titlebar | Adwaita CSD | platform limitation |
| Accent variants | OK | default + blue/purple/pink/red/orange/yellow/green/grey |
| Nord | OK | `scheme nord`; Light/Dark + all accents |
| Solid | OK | `solid on`; opaque Kvantum variants |
| Flatpak / Snap / AppImage | Out | sandbox injection not supported |

## Install readiness checklist

1. EasySur GTK theme is the current GTK theme.
2. WhiteSur icon theme is installed.
3. `kvantum`, `qt6ct`, `qt5ct`, `qqc2-desktop-style` are installed.
4. `kvantum-qt5` is installed for Qt5 apps.
5. `~/.local/bin` is in PATH (or run `eval "$(easysur-qt env)"` in the shell).
6. `easysur-qt doctor` has no warnings.
7. Log out/in after installing (`environment.d`); global X11 is the default.
8. If you need native Wayland, install with `--native-wayland` or run
   `easysur-qt x11-global disable`, then use `run --wayland` for exceptions.
9. Qt5 menu apps normally work via global X11; `override --qt5` is only needed
   for plugin-based exceptions.
10. KDE apps normally work via global X11; `override --kde` is only for
    exceptions.

## Display scaling caveat

Global X11 cannot per-monitor fractional-scale. `easysur-qt doctor` warns for
multiple monitors, text scaling, the Mutter fractional-scaling feature, or
non-1.0 scales in `monitors.xml`. On such a setup use `--native-wayland` or
`run --wayland` for affected apps.

## Verification

```bash
easysur-qt doctor
easysur-qt status
easysur-qt blur status
easysur-qt run --x11 gwenview
```

The `doctor` command checks the GTK theme, icon theme, Qt5 Kvantum, Gala blur
and PATH, and warns about the missing pieces above.
