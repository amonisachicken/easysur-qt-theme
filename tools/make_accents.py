#!/usr/bin/env python3
"""Generate Kvantum accent variants from the default EasySur assets."""
from pathlib import Path
import re
import shutil

from make_palettes import ACCENTS, NORD_ACCENTS, adjust_lightness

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


NORD_LIGHT_MAP = {
    "#ffffff": "#fbfcfd", "#fafafa": "#f8f9fb", "#f9f9f9": "#f6f8fb",
    "#f5f5f5": "#f3f4f6", "#f2f2f2": "#eff1f4", "#f0f0f0": "#eceef2",
    "#ececec": "#e7eaf0", "#e8e8e8": "#e2e6ed", "#e0e0e0": "#dce1e9",
    "#d2d2d2": "#cfd5df", "#c8c8c8": "#c4cbd7", "#b7b7b7": "#b3bccb",
    "#a0a0a0": "#9aa5b8", "#969696": "#8f9bb0", "#808080": "#7d889c",
    "#666666": "#646e80", "#4d4d4d": "#4b5465", "#424242": "#3d4655",
    "#363636": "#2b303b", "#333333": "#2b303b", "#242424": "#1e222a",
    "#000000": "#1e222a", "#3484e2": "#4c7bd9", "#452886": "#5b6b86",
}
NORD_DARK_MAP = {
    "#ffffff": "#d9dce3", "#fdfdfd": "#d9dce3", "#fafafa": "#d9dce3",
    "#f9f9f9": "#e3e6ec", "#f5f5f5": "#d9dce3", "#f2f2f2": "#d3d7df",
    "#f0f0f0": "#cfd5df", "#ececec": "#c4cbd7", "#e8e8e8": "#bfc6d3",
    "#e0e0e0": "#b3bccb", "#dfdfdf": "#d9dce3", "#dedede": "#d9dce3",
    "#dadada": "#d3d7df", "#d2d2d2": "#c4cbd7", "#c8c8c8": "#bfc6d3",
    "#cccccc": "#bfc6d3", "#d0d0d0": "#c4cbd7",
    "#b7b7b7": "#a2abbc", "#b5b5b5": "#a2abbc", "#aaaaaa": "#a2abbc",
    "#a0a0a0": "#9aa5b8", "#9d9d9d": "#9aa5b8", "#9a9a9a": "#8994a9",
    "#969696": "#8f9bb0", "#808080": "#7d889c", "#737373": "#6f7a8c",
    "#707070": "#6b7688", "#696969": "#667184", "#666666": "#646e80",
    "#656565": "#626d80", "#606060": "#5d687a", "#4f4f4f": "#4b5465",
    "#4a4a4a": "#464f5e", "#4d4d4d": "#4b5465", "#444444": "#404958",
    "#424242": "#3d4655", "#3a3a3a": "#343a47", "#383838": "#343a47",
    "#363636": "#2b303b", "#333333": "#2b303b", "#31363b": "#2b303b",
    "#2e2e2e": "#2a2f39", "#2d2d2d": "#282d37", "#2a2a2a": "#252932",
    "#282828": "#252932", "#262626": "#252932", "#242424": "#252932",
    "#1f1f1f": "#1d2025", "#000000": "#1d2025",
    "#3484e2": "#6f9be0", "#452886": "#a2abbc",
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


def make_nord(base_name, accent, bg_map):
    src_name = base_name + ("" if accent == "default" else f"-{accent}")
    src = KVANTUM / src_name
    if not src.is_dir():
        return
    name = f"{base_name}-nord" + ("" if accent == "default" else f"-{accent}")
    dst = KVANTUM / name
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)

    std = shades(ACCENTS[accent])
    nord = shades(NORD_ACCENTS[accent])
    mapping = {std[key].lower(): nord[key] for key in std}
    mapping.update({k.lower(): v for k, v in bg_map.items()})

    svg_src = src / f"{src_name}.svg"
    svg_dst = dst / f"{name}.svg"
    svg_dst.write_text(recolor(svg_src.read_text(encoding="utf-8"), mapping), encoding="utf-8")
    cfg_src = src / f"{src_name}.kvconfig"
    cfg_dst = dst / f"{name}.kvconfig"
    cfg_dst.write_text(recolor(cfg_src.read_text(encoding="utf-8"), mapping), encoding="utf-8")
    print(f"wrote {dst}")


def main():
    for accent in ACCENTS:
        if accent == "default":
            continue
        make_variant("EasySur", accent)
        make_variant("EasySurDark", accent)

    for accent in ACCENTS:
        make_nord("EasySur", accent, NORD_LIGHT_MAP)
        make_nord("EasySurDark", accent, NORD_DARK_MAP)


if __name__ == "__main__":
    main()
