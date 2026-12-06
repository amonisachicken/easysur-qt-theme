#!/usr/bin/env python3
"""Align the imported WhiteSurDark Kvantum SVG with EasySur's accent.

The upstream SVG uses #315bef/#5294e2; EasySur's accent is #0860f2.  This is a
single-pass hex replacement so colors are not remapped twice.
"""
import re
import sys

MAP = {
    "#315bef": "#0860f2",  # primary accent
    "#5294e2": "#3d8bff",  # hover / lighter accent
    "#144fb8": "#0852ce",  # pressed / darker accent
    "#8591e3": "#77aff1",  # pale accent
    "#6179df": "#2e7cf7",  # mid accent
    "#a0b4f8": "#77aff1",  # pale accent (config/svg)
}


def main(path):
    src = open(path, encoding="utf-8").read()
    out = re.sub(r"#[0-9a-fA-F]{6}", lambda m: MAP.get(m.group(0).lower(), m.group(0)), src)
    changed = sum(1 for a, b in zip(re.findall(r"#[0-9a-fA-F]{6}", src),
                                    re.findall(r"#[0-9a-fA-F]{6}", out)) if a != b)
    open(path, "w", encoding="utf-8").write(out)
    print(f"{path}: {changed} color references updated")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        main(p)
