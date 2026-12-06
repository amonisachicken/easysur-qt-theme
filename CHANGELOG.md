# Changelog

## 0.8.0

- **Global X11 is now the default**: `install.sh` writes
  `QT_QPA_PLATFORM=xcb`, so all Qt6/Qt5/KDE apps get EasySur X11 frames
  without per-app overrides. `--native-wayland` / `--no-x11-global` opts out.
- Added `run --wayland` and `wayland` shorthand for per-app Wayland
  exceptions; `--x11`/`--wayland` are mutually exclusive.
- `doctor` now reports global-X11 state and display scaling, and warns when
  global X11 meets multiple monitors, text scaling, Mutter fractional scaling
  or non-1.0 scales in `monitors.xml`.
- `override --kde` / `override --qt5` are now exception tools, not the default
  installation path.

## 0.7.0

- Added **Nord** scheme: Nord base colours, Nord accent palette and Kvantum
  `EasySur-nord-*` variants for Light/Dark and all nine accents.
- Added **solid** mode: install-time `<theme>-solid` Kvantum siblings with
  translucency and blur disabled; palettes/KDE schemes are unchanged.
- New CLI: `scheme standard|nord`, `solid on|off|status`; `accent`, `light`,
  `dark` and `sync` preserve scheme/solid state.
- Added `preview/nord-solid.png` (GNOME/Mutter headless, Nord + purple + solid).

## 0.6.0

- Qt5: `kvantum-qt5`/`qt5ct` style is enforced when available; added
  `override --qt5` / `override --remove --qt5` to create X11/qt5ct launchers
  for detected native Qt5 apps. VLC 3.0 on Arch is Qt6 and is intentionally
  not forced into the Qt5 bucket.
- Accents: default + blue/purple/pink/red/orange/yellow/green/grey, generated
  for Kvantum (Light/Dark), qt6ct/qt5ct palettes and KDE colour schemes.
  `easysur-qt accent NAME` switches them; `light`/`dark` preserve the accent.
- Added `tools/make_accents.py`; `tools/make_palettes.py` now generates the
  full accent matrix.

## 0.5.0

- **Pantheon-first scope**: Pantheon/Gala is the supported target; GNOME is
  second-tier content compatibility (Adwaita frames/CSD on GNOME 51).
- `doctor` now checks GTK theme, icon theme, Qt5 Kvantum, `~/.local/bin` in PATH,
  and Gala blur readiness.
- Added `docs/pantheon.md` and `docs/release.md`; target repository name is
  `easysur-qt-theme`.

## 0.4.1

- Validated the Qt layer against **GNOME 51.2 / Mutter** in the local
  `cachyos-pantheon` container: Kvantum content, native Wayland Adwaita CSD
  and Gala-only blur gating. GNOME 51's Mutter draws X11 frames with Adwaita
  and ignores `org.gnome.desktop.wm.preferences theme`; `x11-wm-theme` was
  therefore removed instead of promising an EasySur titlebar that cannot exist.
- `gala_available` is now desktop-aware, so a headless Gala process does not
  make blur look available in a GNOME session.
- `compositor_name` recognizes a standalone `mutter` process.
- Added GNOME X11 / Wayland preview screenshots.

## 0.4.0

- Scope reframed for GTK desktops: first-tier **Pantheon + GNOME**, native
  Qt6/Qt5/KDE apps; KDE Plasma, Flatpak/Snap/AppImage and native-Wayland
  decoration/blur plugins are explicitly out of scope.
- `status`/`doctor` show detected desktop, compositor and session.
- Blur daemon is gated to Gala; on GNOME/Mutter it reports unsupported instead
  of pretending to blur.
- `x11-wm-theme enable|disable` makes GNOME X11/XWayland frames follow EasySur's
  Metacity assets; the original WM theme is saved and restored on uninstall.
- `docs/scope.md` and README scope section added.

## 0.3.0

- Gala X11 blur bridge: a small user daemon writes `_MUTTER_HINTS=blur=...` to
  Qt/KDE X11 windows so Gala applies real background blur to translucent menus,
  popups and inactive windows.
- `easysur-qt blur enable|disable|status|run|start|stop` and
  `install.sh --with-blur`.
- `easysur-qt x11-global enable|disable` for making all Qt apps X11
  (blur + EasySur titlebar) when native Wayland coverage is not needed.

## 0.2.0

- KDE-wide integration: `[Icons] Theme`, legacy `[General] widgetStyle`, and
  `[KDE] widgetStyle=kvantum` in `kdeglobals`; WhiteSur icon fallback via Breeze.
- `easysur-qt override --kde` / `--remove --kde` for batch X11 desktop entries.
- Konsole Light/Dark profiles and colour schemes, installed and switched with the
  variant.
- Icon theme switches between WhiteSur-light and WhiteSur-dark; qt6ct/qt5ct icon
  themes follow.
- X11 desktop overrides include `QT_QUICK_CONTROLS_STYLE` for QML KDE apps.
- Validated Gwenview, Konsole, Koko (Kirigami/QML), Smb4K and Krita.

## 0.1.1

- Write `KDE/widgetStyle=kvantum` into `kdeglobals` so KDE 6.3+ `KStyleManager`
  does not fall back to Breeze (KCalc, Gwenview, ...).
- Add `easysur-qt override` for per-app X11 desktop entries and
  `easysur-qt run --style`.
- Add a KCalc recipe (`override kcalc --style Fusion`).

## 0.1.0

- Initial Qt port for Pantheon.
- Kvantum EasySur / EasySurDark themes (from WhiteSur-kde assets).
- qt6ct and qt5ct palettes.
- KDE colour schemes and `kdeglobals` merge for QML/KDE apps.
- Qt Quick Controls via `qqc2-desktop-style`.
- `easysur-qt` CLI: light/dark/toggle/sync/status/doctor/run/env/autostart/watch.
- Optional X11 mode for the real EasySur gradient titlebar.
- Installer/uninstaller with original-config backup and restore.
