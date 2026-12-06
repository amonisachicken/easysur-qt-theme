#!/usr/bin/env python3
"""Generate Kvantum accent variants from the default EasySur assets."""
from pathlib import Path
import re
import shutil

from make_palettes import ACCENTS, adjust_lightness

ROOT = Path(__file__).resolve().parents[1]
KVANTUM = ROOT / "src" / "Kvantum"

BASE_TOKENS = {
    "#0860f2": "primary",
    "#3d8bff": "hover",
    "#0852ce": "pressed",
    "#0e4bb4": "pressed",
    "#77aff1": "pale",
    "#2e7cf7": "mid",
}


def shades(accent):
    return {
        "primary": accent,
        "hover": adjust_lightness(accent, 0.08),
        "pressed": adjust_lightness(accent, -0.12),
        "pale": adjust_lightness(accent, 0.30),
        "mid": adjust_lightness(accent, 0.15),
    }


def recolor(text, mapping):
    def sub(m):
        return mapping.get(m.group(0).lower(), m.group(0))
    return re.sub(r"#[0-9a-fA-F]{6}", sub, text)


def make_variant(base_name, accent):
    src = KVANTUM / base_name
    if not src.is_dir():
        return
    name = f"{base_name}-{accent}"
    dst = KVANTUM / name
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    shade_map = shades(ACCENTS[accent])
    mapping = {token: shade_map[key] for token, key in BASE_TOKENS.items()}

    svg_src = src / f"{base_name}.svg"
    svg_dst = dst / f"{name}.svg"
    svg_dst.write_text(recolor(svg_src.read_text(encoding="utf-8"), mapping), encoding="utf-8")

    cfg_src = src / f"{base_name}.kvconfig"
    cfg_dst = dst / f"{name}.kvconfig"
    cfg_dst.write_text(recolor(cfg_src.read_text(encoding="utf-8"), mapping), encoding="utf-8")
    print(f"wrote {dst}")


def main():
    for accent in ACCENTS:
        if accent == "default":
            continue
        make_variant("EasySur", accent)
        make_variant("EasySurDark", accent)


if __name__ == "__main__":
    main()
