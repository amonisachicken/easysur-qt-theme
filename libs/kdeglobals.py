#!/usr/bin/env python3
"""Merge an EasySur .colors scheme into ~/.config/kdeglobals.

Kirigami / qqc2-desktop-style reads KColorScheme from kdeglobals, not from the
Qt palette.  Keeping the [Colors:*] sections in sync is what makes dark QML
apps (and KDE apps such as Gwenview) readable.
"""
from __future__ import annotations

import os
import sys


def parse(path):
    sections = []
    current = None
    if not os.path.exists(path):
        return sections
    with open(path, "r", encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            stripped = line.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                current = [stripped[1:-1], []]
                sections.append(current)
            elif current is not None:
                current[1].append(line)
    return sections


def scheme_sections(path):
    wanted = []
    for name, lines in parse(path):
        if name == "General" or name.startswith("Colors:") or name.startswith("ColorEffects:"):
            wanted.append([name, lines])
    return wanted


def merge(scheme_path, target_path, icon_theme=None):
    scheme = scheme_sections(scheme_path)
    scheme_general = next((s for s in scheme if s[0] == "General"), ["General", []])
    color_scheme = ""
    for line in scheme_general[1]:
        if line.strip().startswith("ColorScheme="):
            color_scheme = line.split("=", 1)[1].strip()

    target = parse(target_path)
    result = []
    seen_general = False
    seen_kde = False
    seen_icons = False
    for name, lines in target:
        if name.startswith("Colors:") or name.startswith("ColorEffects:"):
            continue
        if name == "General":
            seen_general = True
            kept = [l for l in lines if not l.strip().startswith(("ColorScheme=", "widgetStyle="))]
            if color_scheme:
                kept.append(f"ColorScheme={color_scheme}")
            # Legacy KF5 location; KF6 uses [KDE] widgetStyle.
            kept.append("widgetStyle=kvantum")
            result.append(["General", kept])
        elif name == "Icons":
            seen_icons = True
            kept = [l for l in lines if not l.strip().startswith("Theme=")]
            if icon_theme:
                kept.append(f"Theme={icon_theme}")
            result.append(["Icons", kept])
        elif name == "KDE":
            # KDE 6.3+ KStyleManager reads KDE/widgetStyle; without it KDE apps
            # (KCalc, Gwenview, ...) fall back to Breeze.
            seen_kde = True
            kept = [l for l in lines if not l.strip().startswith("widgetStyle=")]
            kept.append("widgetStyle=kvantum")
            result.append(["KDE", kept])
        else:
            result.append([name, lines])
    if not seen_general:
        result.insert(0, ["General", [f"ColorScheme={color_scheme}"] if color_scheme else []])
    if not seen_kde:
        result.append(["KDE", ["widgetStyle=kvantum"]])
    if not seen_icons and icon_theme:
        result.append(["Icons", [f"Theme={icon_theme}"]])

    for name, lines in scheme:
        if name == "General":
            continue
        result.append([name, lines])

    os.makedirs(os.path.dirname(target_path) or ".", exist_ok=True)
    tmp = target_path + ".easysur-qt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        for name, lines in result:
            fh.write(f"[{name}]\n")
            for line in lines:
                fh.write(line + "\n")
            fh.write("\n")
    os.replace(tmp, target_path)


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit("usage: kdeglobals.py SCHEME.colors KDEGLOBALS [ICON_THEME]")
    merge(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) == 4 else None)


if __name__ == "__main__":
    main()
